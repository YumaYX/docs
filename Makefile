ZOLA ?= zola

ZOLA_VERSION := $(shell grep -oE 'ZOLA_VERSION=[0-9.]+' .github/workflows/gh-pages.yml | head -1 | cut -d= -f2)

.PHONY: s serve edit build check-zola clean pub port

s: serve

edit:
	./tools/edit.sh

serve:
	$(ZOLA) serve --interface 0.0.0.0 --port 4001 --base-url /

check-zola:
	@have=$$($(ZOLA) --version 2>/dev/null | awk '{print $$2}'); \
	if [ "$$have" != "$(ZOLA_VERSION)" ]; then \
	  echo "warning: local zola '$$have' != CI '$(ZOLA_VERSION)'"; \
	fi

build: check-zola
	$(ZOLA) build

clean:
	git clean -fd

pub:
	git status
	sleep 5
	git add .
	git commit -am 'update'
	git push

port:
	sudo dnf -y install firewalld
	sudo systemctl restart firewalld
	sudo firewall-cmd --permanent --zone=public --add-port=4001/tcp
	sudo firewall-cmd --reload
