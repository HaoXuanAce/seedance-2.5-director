(() => {
  "use strict";

  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
  const storageKey = "seedance-director-workbench-v1";

  const form = $("#promptForm");
  const assets = $("#assetRows");
  const timeline = $("#timelineRows");
  const output = $("#output");
  const findingsBox = $("#findings");

  function updateHostedLinks() {
    if (!location.hostname.endsWith(".github.io")) return;
    const owner = location.hostname.split(".")[0];
    const repository = location.pathname.split("/").filter(Boolean)[0];
    if (!owner || !repository) return;
    const repositoryUrl = `https://github.com/${owner}/${repository}`;
    $$('[data-repo-link]').forEach((link) => { link.href = repositoryUrl; });
    $$('[data-repo-file]').forEach((link) => {
      link.href = `${repositoryUrl}/blob/main/${encodeURIComponent(link.dataset.repoFile)}`;
    });
  }

  function addAsset(data = {}) {
    const row = $("#assetTemplate").content.firstElementChild.cloneNode(true);
    $(".asset-type", row).value = data.type || "图片";
    $(".asset-index", row).value = data.index || assets.children.length + 1;
    $(".asset-role", row).value = data.role || "";
    $(".asset-exclude", row).value = data.exclude || "";
    $(".remove-button", row).addEventListener("click", () => {
      row.remove(); saveDraft();
    });
    assets.append(row);
  }

  function addBeat(data = {}) {
    const card = $("#beatTemplate").content.firstElementChild.cloneNode(true);
    $(".beat-start", card).value = data.start ?? 0;
    $(".beat-end", card).value = data.end ?? 3;
    $(".beat-action", card).value = data.action || "";
    $(".beat-camera", card).value = data.camera || "";
    $(".beat-audio", card).value = data.audio || "";
    $(".beat-remove", card).addEventListener("click", () => {
      card.remove(); saveDraft();
    });
    timeline.append(card);
  }

  function readAssets() {
    return $$(".asset-row", assets).map((row) => ({
      type: $(".asset-type", row).value,
      index: Number($(".asset-index", row).value) || 1,
      role: $(".asset-role", row).value.trim(),
      exclude: $(".asset-exclude", row).value.trim(),
    }));
  }

  function readBeats() {
    return $$(".timeline-card", timeline).map((card) => ({
      start: Number($(".beat-start", card).value),
      end: Number($(".beat-end", card).value),
      action: $(".beat-action", card).value.trim(),
      camera: $(".beat-camera", card).value.trim(),
      audio: $(".beat-audio", card).value.trim(),
    }));
  }

  function collect() {
    return {
      platform: $("#platform").value,
      task: $("#task").value,
      duration: Number($("#duration").value) || 15,
      aspect: $("#aspect").value,
      channel: $("#channel").value.trim(),
      shotStructure: $("#shotStructure").value.trim(),
      noSubtitle: $("#noSubtitle").checked,
      oneTake: $("#oneTake").checked,
      stableEnding: $("#stableEnding").checked,
      subject: $("#subject").value.trim(),
      location: $("#location").value.trim(),
      event: $("#event").value.trim(),
      style: $("#style").value.trim(),
      startState: $("#startState").value.trim(),
      audio: $("#audio").value.trim(),
      continuity: $("#continuity").value.trim(),
      endState: $("#endState").value.trim(),
      constraints: $("#constraints").value.trim(),
      assets: readAssets(),
      beats: readBeats(),
    };
  }

  function renderPrompt(data) {
    const structure = data.oneTake ? "一镜到底，全程无切镜" : (data.shotStructure || "按时间轴合理切镜");
    const subtitle = data.noSubtitle ? "无字幕，不自动生成屏幕文字" : "字幕策略按用户要求执行";
    const lines = [
      "【交付规格】",
      `${data.duration}秒，${data.aspect}，${data.task}，${structure}${data.channel ? `，用于${data.channel}` : ""}；${subtitle}。`,
    ];

    const activeAssets = data.assets.filter((item) => item.role || item.exclude);
    if (activeAssets.length) {
      lines.push("", "【素材绑定】");
      activeAssets.forEach((item) => {
        const role = item.role ? `只参考${item.role}` : "请为该素材指定明确参考职责";
        const exclude = item.exclude ? `；不参考${item.exclude}` : "";
        lines.push(`@${item.type}${item.index}：${role}${exclude}。`);
      });
    }

    if (data.subject || data.location || data.event || data.style) {
      lines.push("", "【一句话梗概】");
      let runline = data.subject || "主体";
      if (data.location) runline += `在${data.location}`;
      if (data.event) runline += `经历${data.event}`;
      if (data.style) runline += `，整体为${data.style}`;
      lines.push(`${runline}。`);
    }

    if (data.startState) lines.push("", "【起始状态】", `第0秒：${stripPeriod(data.startState)}。`);

    const activeBeats = data.beats.filter((item) => item.action || item.camera || item.audio);
    if (activeBeats.length) {
      lines.push("", "【时间轴】");
      activeBeats.forEach((beat) => {
        const parts = [];
        if (beat.action) parts.push(stripPeriod(beat.action));
        if (beat.camera) parts.push(`镜头：${stripPeriod(beat.camera)}`);
        if (beat.audio) parts.push(`声音：${stripPeriod(beat.audio)}`);
        lines.push(`${beat.start}-${beat.end}秒：${parts.join("；")}。`);
      });
    }

    if (data.audio) lines.push("", "【全局声音】", `${stripPeriod(data.audio)}。`);
    if (data.continuity || data.endState || data.constraints) {
      lines.push("", "【连续性与结束状态】");
      if (data.continuity) lines.push(`${stripPeriod(data.continuity)}。`);
      if (data.endState) lines.push(`最终状态：${stripPeriod(data.endState)}${data.stableEnding ? "，镜头稳定保持1秒" : ""}。`);
      if (data.constraints) lines.push(`${stripPeriod(data.constraints)}。`);
    }
    return lines.join("\n");
  }

  function stripPeriod(value) {
    return value.replace(/[。；;，,\s]+$/g, "");
  }

  function evaluate(data) {
    const result = [];
    let score = 100;
    const add = (level, text, penalty = 0) => { result.push({ level, text }); score -= penalty; };

    if (!data.subject || !data.event) add("warn", "补充主体与核心事件，故事主轴会更明确", 8);
    else add("pass", "主体和核心事件已明确");

    if (!data.startState) add("warn", "缺少第0秒人物、道具、镜头和环境状态", 10);
    else add("pass", "起始状态已建立");

    const activeAssets = data.assets.filter((item) => item.role || item.exclude);
    const incompleteAssets = activeAssets.filter((item) => !item.role).length;
    if (incompleteAssets) add("warn", `${incompleteAssets} 个素材缺少参考职责`, Math.min(15, incompleteAssets * 5));
    else if (activeAssets.length) add("pass", `${activeAssets.length} 个素材已绑定职责`);

    if (data.platform === "即梦网页端" && activeAssets.length > 12) add("error", "即梦网页端素材数超过产品页当前标注的12个", 18);
    if (data.platform === "BytePlus ModelArk" && activeAssets.length > 50) add("error", "BytePlus素材数超过50个", 18);

    const beats = data.beats.filter((item) => item.action || item.camera || item.audio).sort((a, b) => a.start - b.start);
    if (!beats.length && data.duration > 8) add("warn", "超过8秒但没有时间轴段落", 12);
    if (beats.length) {
      let timelineOk = beats[0].start === 0;
      for (let i = 0; i < beats.length; i += 1) {
        if (beats[i].end <= beats[i].start) timelineOk = false;
        if (i && beats[i].start !== beats[i - 1].end) timelineOk = false;
      }
      if (beats[beats.length - 1].end !== data.duration) timelineOk = false;
      if (timelineOk) add("pass", `时间轴连续覆盖0-${data.duration}秒`);
      else add("error", `时间轴有空档、重叠或未覆盖到${data.duration}秒`, 18);
      if (beats.length > Math.max(4, Math.ceil(data.duration / 2))) add("warn", "时间段过密，可能导致高频切换", 6);
    }

    const cutLanguage = /切镜|快切|硬切|蒙太奇/.test(data.shotStructure + data.beats.map((item) => item.camera).join(" "));
    if (data.oneTake && cutLanguage) add("error", "一镜到底与切镜指令冲突", 15);
    if (!data.audio && !data.beats.some((item) => item.audio)) add("warn", "未说明声音或静音策略", 7);
    else add("pass", "声音层已安排");
    if (!data.continuity) add("warn", "缺少身份、产品、道具或方向连续性", 9);
    else add("pass", "连续性锚点已声明");
    if (!data.endState) add("warn", "缺少最终人物、物体和镜头状态", 9);
    else add("pass", "结束状态已明确");

    return { score: Math.max(0, score), findings: result };
  }

  function renderFindings(report) {
    findingsBox.replaceChildren();
    report.findings.slice(0, 7).forEach((item) => {
      const row = document.createElement("div");
      row.className = `finding ${item.level}`;
      const badge = document.createElement("b");
      badge.textContent = item.level === "pass" ? "PASS" : item.level === "error" ? "ERR" : "WARN";
      const text = document.createElement("span");
      text.textContent = item.text;
      row.append(badge, text);
      findingsBox.append(row);
    });
    $("#score").textContent = report.score;
    $("#scoreBar").style.width = `${report.score}%`;
    $("#scoreBar").style.background = report.score >= 85 ? "var(--acid)" : report.score >= 65 ? "#ffc857" : "var(--signal)";
  }

  function updatePlatformNote() {
    const platform = $("#platform").value;
    const task = $("#task").value;
    let note = "平台参数会更新，提交前请核对当前生成界面。";
    if (platform === "即梦网页端") note = "即梦产品页当前标注最多12个参考素材、页面展示720P；不要直接套用BytePlus的50素材额度。";
    if (platform === "BytePlus ModelArk") note = "BytePlus官方指南：最长30秒，最多50个参考素材；编辑任务ratio=adaptive、duration=-1，编辑/延长推荐MOV。";
    if (["严格首帧", "严格首尾帧", "视频编辑", "音频编辑", "向后延长", "向前延长"].includes(task)) note += " 当前属于锁定任务，画幅或时长会由输入素材决定。";
    $("#platformNote").textContent = note;
  }

  function generate() {
    const data = collect();
    const prompt = renderPrompt(data);
    output.value = prompt;
    $("#charCount").textContent = `${prompt.length} 字`;
    $("#sceneLabel").textContent = (data.subject || data.task).slice(0, 16).toUpperCase();
    let take = 1;
    try {
      take = (Number(localStorage.getItem("seedance-take")) || 0) + 1;
      localStorage.setItem("seedance-take", String(take));
    } catch (_) { /* Storage can be disabled without blocking prompt generation. */ }
    $("#takeLabel").textContent = String(take).padStart(2, "0");
    renderFindings(evaluate(data));
    updatePlatformNote();
    saveDraft();
  }

  function saveDraft() {
    try { localStorage.setItem(storageKey, JSON.stringify(collect())); } catch (_) { /* Private mode can reject storage. */ }
  }

  function restoreDraft() {
    try {
      const raw = localStorage.getItem(storageKey);
      if (!raw) return false;
      loadData(JSON.parse(raw));
      return true;
    } catch (_) { return false; }
  }

  function loadData(data) {
    const fields = ["platform", "task", "duration", "aspect", "channel", "shotStructure", "subject", "location", "event", "style", "startState", "audio", "continuity", "endState", "constraints"];
    fields.forEach((key) => { if (data[key] !== undefined && $(`#${key}`)) $(`#${key}`).value = data[key]; });
    ["noSubtitle", "oneTake", "stableEnding"].forEach((key) => { if (data[key] !== undefined) $(`#${key}`).checked = Boolean(data[key]); });
    assets.replaceChildren();
    (data.assets || []).forEach(addAsset);
    timeline.replaceChildren();
    (data.beats || []).forEach(addBeat);
    if (!assets.children.length) addAsset();
    if (!timeline.children.length) addBeat();
    updatePlatformNote();
  }

  function exampleData() {
    return {
      platform: "即梦网页端", task: "参考生视频", duration: 15, aspect: "9:16", channel: "小红书信息流",
      shotStructure: "允许3次切镜", noSubtitle: true, oneTake: false, stableEnding: true,
      subject: "雨夜加班后的年轻女性", location: "街角便利店", event: "打开冰咖啡，从疲惫停顿变为清醒出发",
      style: "写实都市产品广告，冷柜白光与街道暖橙色形成冷暖对比，表演克制",
      startState: "同一罐咖啡立在冷柜第二层中央、标签正对镜头；女主身体朝右、右手垂下；镜头在冷柜内部极近景静止，窗外细雨持续",
      assets: [
        { type: "图片", index: 1, role: "咖啡罐瓶型、银黑配色、标签与Logo位置", exclude: "背景、摆放角度和棚拍光线" },
        { type: "图片", index: 2, role: "女主身份、短发与灰色风衣", exclude: "姿势、白色背景和棚拍表情" },
        { type: "视频", index: 1, role: "镜头节奏和金属反光匹配切", exclude: "原人物、产品、场景、文字和音乐" },
        { type: "音频", index: 1, role: "80 BPM节拍与情绪抬升", exclude: "人声" },
      ],
      beats: [
        { start: 0, end: 3, action: "凝露沿Logo右侧下滑，女主拉开冷柜门；结束时标签完整清晰", camera: "极近景，只做轻微后移", audio: "冷柜嗡鸣、细雨和柜门开启声" },
        { start: 3, end: 7, action: "从罐身高光匹配切，女主用右手取出同一罐咖啡；结束时咖啡停在胸前、标签朝外", camera: "女主左后方中近景，与手等速侧跟", audio: "音乐第一拍进入，保留柜门闭合声" },
        { start: 7, end: 11, action: "拇指打开拉环，女主喝一口后抬眼，肩部从松垮变为挺直", camera: "拉环极近特写切到面部中近景", audio: "拉环爆响与低频重拍严格同步" },
        { start: 11, end: 15, action: "女主走入右侧雨夜，镜头留在窗边同款产品；最终标签正对镜头", camera: "低机位缓慢推近后停稳", audio: "音乐第14秒收束，最后保留半秒雨声" },
      ],
      audio: "环境声以冷柜嗡鸣和细雨为底，关键动作声清楚，音乐不盖过产品声音",
      continuity: "全程同一女主、灰色风衣和同一罐产品；咖啡始终在右手；标签、Logo和配色不变形、不镜像、不复制；人物运动方向由左向右",
      endState: "女主离开画面右侧，产品位于中心，标签无遮挡，背景车灯形成暖色散景",
      constraints: "无字幕、无水印、无额外产品、无多余人物特写",
    };
  }

  async function copyPrompt() {
    if (!output.value) generate();
    try {
      await navigator.clipboard.writeText(output.value);
    } catch (_) {
      output.removeAttribute("readonly"); output.select(); document.execCommand("copy"); output.setAttribute("readonly", "");
    }
    $("#copyStatus").textContent = "已复制到剪贴板";
    setTimeout(() => { $("#copyStatus").textContent = ""; }, 1800);
  }

  function downloadPrompt() {
    if (!output.value) generate();
    const blob = new Blob([output.value], { type: "text/plain;charset=utf-8" });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = `seedance-prompt-${new Date().toISOString().slice(0, 10)}.txt`;
    link.click();
    URL.revokeObjectURL(link.href);
  }

  $("#addAsset").addEventListener("click", () => addAsset());
  $("#addBeat").addEventListener("click", () => {
    const beats = readBeats();
    const start = beats.length ? beats[beats.length - 1].end : 0;
    addBeat({ start, end: Math.min(Number($("#duration").value) || start + 3, start + 3) });
  });
  form.addEventListener("submit", (event) => { event.preventDefault(); generate(); });
  form.addEventListener("input", saveDraft);
  form.addEventListener("change", () => { saveDraft(); updatePlatformNote(); });
  $("#loadExample").addEventListener("click", () => { loadData(exampleData()); generate(); });
  $("#resetForm").addEventListener("click", () => {
    if (!window.confirm("清空当前工作台内容？")) return;
    try { localStorage.removeItem(storageKey); } catch (_) { /* Continue clearing the visible form. */ }
    form.reset(); assets.replaceChildren(); timeline.replaceChildren(); addAsset(); addBeat(); output.value = "";
    $("#score").textContent = "—"; $("#scoreBar").style.width = "0"; $("#charCount").textContent = "0 字";
    findingsBox.innerHTML = '<p class="empty-state">填写左侧场记表，生成可直接粘贴的 Prompt。</p>';
  });
  $("#copyOutput").addEventListener("click", copyPrompt);
  $("#downloadOutput").addEventListener("click", downloadPrompt);
  $("#themeButton").addEventListener("click", () => {
    document.body.classList.toggle("light");
    try { localStorage.setItem("seedance-theme", document.body.classList.contains("light") ? "light" : "dark"); } catch (_) { /* Theme still works for this session. */ }
  });
  document.addEventListener("keydown", (event) => {
    if ((event.metaKey || event.ctrlKey) && event.key === "Enter") { event.preventDefault(); generate(); }
  });

  try { if (localStorage.getItem("seedance-theme") === "light") document.body.classList.add("light"); } catch (_) { /* Use dark theme by default. */ }
  if (!restoreDraft()) {
    addAsset({ type: "图片", index: 1 });
    [[0, 3], [3, 7], [7, 11], [11, 15]].forEach(([start, end]) => addBeat({ start, end }));
  }
  updateHostedLinks();
  updatePlatformNote();
})();
