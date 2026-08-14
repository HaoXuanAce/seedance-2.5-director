.PHONY: test check demo recommend install-dry-run package serve verify

test:
	python3 -m unittest discover -s tests -v

check:
	python3 tools/check_repo.py

demo:
	python3 tools/project_cli.py validate projects/coffee-ad.project.json
	python3 tools/project_cli.py render projects/coffee-ad.project.json | python3 tools/prompt_lint.py --duration 15 --platform jimeng

recommend:
	python3 tools/recipe_cli.py recommend "15秒直播带货商品讲解" --duration 15 --aspect 9:16

install-dry-run:
	python3 tools/install_skill.py --target agents --dry-run

package:
	python3 tools/package_skill.py

serve:
	python3 -m http.server 8000

verify: test check demo
