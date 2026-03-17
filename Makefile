CC := gcc
CYTHON := uv run cython
PYTHON_INCLUDES := $(shell uv run python3-config --includes)
PYTHON_LDFLAGS := $(shell uv run python3-config --ldflags)
CFLAGS := -shared -fPIC $(PYTHON_INCLUDES)
LDFLAGS := $(PYTHON_LDFLAGS)

EXAMPLES_WITH_C := dictionary-map metaclass-crash meta-metaclass mro-metaclass simple-metaclass static-attribute
EXAMPLES_PURE := simple-cdef-class
EXAMPLES := $(EXAMPLES_WITH_C) $(EXAMPLES_PURE)

TARGETS := $(addsuffix /greetings.so, $(EXAMPLES))

# Disable built-in implicit rules to avoid circular .pyx <-> .pyx.c warnings
MAKEFLAGS += -r

all: $(TARGETS)

# Compile common/greetings.c once
common/greetings.o: common/greetings.c common/greetings.h
	$(CC) -fPIC -c $< -o $@

# Cython -> C
%/greetings.pyx.c: %/greetings.pyx
	$(CYTHON) $< -o $@

# Examples that link against common/greetings.o
$(addsuffix /greetings.so, $(EXAMPLES_WITH_C)): %/greetings.so: %/greetings.pyx.c common/greetings.o
	$(CC) $(CFLAGS) -Icommon $< common/greetings.o -o $@ $(LDFLAGS)

# Pure Cython example (no C dependency)
simple-cdef-class/greetings.so: simple-cdef-class/greetings.pyx.c
	$(CC) $(CFLAGS) $< -o $@ $(LDFLAGS)

clean:
	rm -f common/greetings.o
	rm -f $(addsuffix /greetings.so, $(EXAMPLES))
	rm -f $(addsuffix /greetings.pyx.c, $(EXAMPLES))

test: all
	@for ex in $(EXAMPLES); do \
		echo "=== $$ex ==="; \
		if [ "$$ex" = "metaclass-crash" ]; then \
			echo "(expected segfault)"; \
		fi; \
		cd $$ex && uv run python example.py; ret=$$?; cd ..; \
		if [ "$$ex" = "metaclass-crash" ] && [ $$ret -ne 0 ]; then \
			echo "(crashed as expected)"; \
		fi; \
		echo; \
	done

.PHONY: all clean test
