# Write firmware_manifest.json beside the PICO2 Test Board image (#454,
# ETB-SUP8-001 §6.1). Run by the build after the UF2 is made:
#
#   cmake -DSOURCE_DIR=<firmware dir> -DIMAGE=<uf2> -DMANIFEST=<json>
#         -DGIT_SHA=<sha> -P write_manifest.cmake
#
# The version and the line protocol are read from where the firmware declares
# them, so the manifest cannot disagree with what the board answers to
# `rd version`. The image carries no date of its own; the manifest's is UTC,
# ISO 8601, and honours SOURCE_DATE_EPOCH, which CI pins to the commit, so
# rebuilding the same commit gives the same manifest.

foreach(required SOURCE_DIR IMAGE MANIFEST)
	if(NOT DEFINED ${required})
		message(FATAL_ERROR "write_manifest.cmake: ${required} is not set")
	endif()
endforeach()
if(NOT EXISTS "${IMAGE}")
	message(FATAL_ERROR "write_manifest.cmake: no image at ${IMAGE}")
endif()

file(STRINGS "${SOURCE_DIR}/include/firmware_version.h" version_line
	REGEX "^#define[ \t]+FIRMWARE_VERSION[ \t]+\"")
string(REGEX REPLACE "^#define[ \t]+FIRMWARE_VERSION[ \t]+\"([^\"]*)\".*" "\\1"
	version "${version_line}")
file(STRINGS "${SOURCE_DIR}/include/protocol.h" protocol_line
	REGEX "^#define[ \t]+PROTO_VERSION[ \t]+\"")
string(REGEX REPLACE "^#define[ \t]+PROTO_VERSION[ \t]+\"([^\"]*)\".*" "\\1"
	protocol "${protocol_line}")
if(version STREQUAL "" OR protocol STREQUAL "")
	message(FATAL_ERROR "write_manifest.cmake: version or protocol not found")
endif()

string(TIMESTAMP built "%Y-%m-%dT%H:%M:%SZ" UTC)
file(SHA256 "${IMAGE}" sha256)
get_filename_component(image_name "${IMAGE}" NAME)

file(WRITE "${MANIFEST}"
"{
  \"version\": \"${version}\",
  \"built\": \"${built}\",
  \"protocol\": \"${protocol}\",
  \"model\": \"Raspberry Pi Pico 2 (RP2350)\",
  \"image\": \"${image_name}\",
  \"sha256\": \"${sha256}\",
  \"source_commit\": \"${GIT_SHA}\"
}
")
message(STATUS "wrote ${MANIFEST}")
