all: sync

%.png: %.dot
	dot -Tpng -o $@ $<

sync: sync.py sync.files
	python $^

