all: tests

tests:
	unittest -v -f tests/test_runner.py

.PHONY: all tests