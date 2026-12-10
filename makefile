ZOLA ?= zola

s: serve

serve:
	$(ZOLA) serve --interface 0.0.0.0 --port 4001 --base-url /

build:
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
