# Starter Makefile: adjust the compiler flags and libraries for this project.
CC ?= cc
CFLAGS ?= -Wall -Wextra -O2
LDFLAGS ?=
LDLIBS ?=

TARGET ?= program
SOURCES := $(wildcard *.c)

.PHONY: all clean

all: $(TARGET)

$(TARGET): $(SOURCES)
	$(CC) $(CFLAGS) $(SOURCES) $(LDFLAGS) $(LDLIBS) -o $@

clean:
	rm -f $(TARGET)
