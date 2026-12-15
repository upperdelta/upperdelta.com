PYTHON ?= python3
PORT ?= 8000

.PHONY: build serve server clean

build:
	$(PYTHON) scripts/build.py

serve: build
	$(PYTHON) -m http.server $(PORT) --directory dist

server: serve

clean:
	rm -rf dist
