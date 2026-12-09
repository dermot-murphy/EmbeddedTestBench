# ETB S2-LP kit firmware (#84): build with arm-none-eabi-gcc.
#
#   make                  build/s2lp_kit.elf, .hex, .bin and .map
#   make manifest         the image, and build/firmware_manifest.json beside it
#   make ARM_PREFIX=<dir>/arm-none-eabi-   use a toolchain that is not on PATH
#
# Needs no vendor package: the startup, linker script and register
# definitions are this firmware's own.

ARM_PREFIX ?= arm-none-eabi-
CC      := $(ARM_PREFIX)gcc
OBJCOPY := $(ARM_PREFIX)objcopy
SIZE    := $(ARM_PREFIX)size

BUILD   := build
TARGET  := $(BUILD)/s2lp_kit

SOURCES := src/startup.c src/main.c src/hal_l053.c src/s2lp.c src/rx.c src/tx.c src/ring.c src/cmd.c
OBJECTS := $(patsubst src/%.c,$(BUILD)/%.o,$(SOURCES))

CPU     := -mcpu=cortex-m0plus -mthumb
CFLAGS  := $(CPU) -std=c11 -Os -g -ffunction-sections -fdata-sections \
           -Wall -Wextra -Wconversion -Wshadow -Wstrict-prototypes -Werror \
           -Iinclude -Isrc
LDFLAGS := $(CPU) -nostartfiles -Tstm32l053r8.ld -Wl,--gc-sections \
           -Wl,-Map=$(TARGET).map --specs=nano.specs --specs=nosys.specs

# The build's identity, for the manifest (ETB-SUP8-001 §6.1, #454). The version
# and the line protocol are read from where the firmware declares them, so the
# manifest cannot disagree with what the board answers to `id`. The image
# carries no date of its own; the manifest's is UTC, ISO 8601, and honours
# SOURCE_DATE_EPOCH, which CI pins to the commit, so rebuilding the same commit
# gives the same manifest.
FIRMWARE_VERSION := $(shell sed -n 's/^\#define FIRMWARE_VERSION[ \t]*"\(.*\)".*/\1/p' include/firmware_version.h)
PROTOCOL_VERSION := $(shell sed -n 's/^\#define PROTO_VERSION[ \t]*(\([0-9]*\)U).*/\1/p' include/protocol.h)
SOURCE_DATE_EPOCH ?= $(shell date -u +%s)
DATE_FORMAT := +%Y-%m-%dT%H:%M:%SZ
FIRMWARE_BUILD_DATE := $(shell date -u -d @$(SOURCE_DATE_EPOCH) $(DATE_FORMAT) 2>/dev/null || date -u -r $(SOURCE_DATE_EPOCH) $(DATE_FORMAT))
MANIFEST := $(BUILD)/firmware_manifest.json

.PHONY: all clean manifest

all: $(TARGET).hex $(TARGET).bin
	$(SIZE) $(TARGET).elf

$(BUILD):
	mkdir -p $(BUILD)

$(BUILD)/%.o: src/%.c | $(BUILD)
	$(CC) $(CFLAGS) -c $< -o $@

$(TARGET).elf: $(OBJECTS) stm32l053r8.ld
	$(CC) $(LDFLAGS) $(OBJECTS) -o $@

$(TARGET).hex: $(TARGET).elf
	$(OBJCOPY) -O ihex $< $@

$(TARGET).bin: $(TARGET).elf
	$(OBJCOPY) -O binary $< $@

# Written beside the images it describes, from the images just built.
manifest: all
	@test -n "$(FIRMWARE_VERSION)" || { echo "manifest: FIRMWARE_VERSION not found in include/firmware_version.h" >&2; exit 1; }
	@test -n "$(PROTOCOL_VERSION)" || { echo "manifest: PROTO_VERSION not found in include/protocol.h" >&2; exit 1; }
	@test -n "$(FIRMWARE_BUILD_DATE)" || { echo "manifest: the build date could not be formatted" >&2; exit 1; }
	@printf '{\n' > $(MANIFEST)
	@printf '  "version": "%s",\n'  "$(FIRMWARE_VERSION)"    >> $(MANIFEST)
	@printf '  "built": "%s",\n'    "$(FIRMWARE_BUILD_DATE)" >> $(MANIFEST)
	@printf '  "protocol": "%s",\n' "$(PROTOCOL_VERSION)"    >> $(MANIFEST)
	@printf '  "model": "%s",\n'    "NUCLEO-L053R8 + S2-LP"  >> $(MANIFEST)
	@printf '  "hex": "%s",\n'      "s2lp_kit.hex"           >> $(MANIFEST)
	@printf '  "bin": "%s",\n'      "s2lp_kit.bin"           >> $(MANIFEST)
	@printf '  "sha256": "%s",\n'   "$$(sha256sum $(TARGET).hex | cut -d' ' -f1)" >> $(MANIFEST)
	@printf '  "bin_sha256": "%s"\n' "$$(sha256sum $(TARGET).bin | cut -d' ' -f1)" >> $(MANIFEST)
	@printf '}\n' >> $(MANIFEST)
	@echo wrote $(MANIFEST)

clean:
	rm -rf $(BUILD)
