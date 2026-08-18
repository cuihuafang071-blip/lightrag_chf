# Corrected P0 v2 Successor Local Tool Inventory

Inventory date: `2026-07-24`

This tools-unresolved successor inherits the read-only version/path/hash
inventory. No fixture, module, HTTP client, socket, writer, or extractor was
run. No tool was installed, upgraded, or substituted.

## Operating system

```text
product=macOS
version=15.6.1
build=24G90
kernel=Darwin 24.6.0
architecture=arm64
```

## Python

```text
status=AVAILABLE_INVENTORIED_NOT_USED_TO_IMPORT_CREATED_MODULES
version=3.13.7
command_path=/Library/Frameworks/Python.framework/Versions/3.13/bin/python3
realpath=/Library/Frameworks/Python.framework/Versions/3.13/bin/python3.13
binary_sha256=406d73d07e33e164d986326fde00b85c2b8f4ed2c33278142c8431588fe2df14
```

## HTML parser candidate

```text
tool=html5lib
status=UNAVAILABLE_NOT_INSTALLED
version=UNKNOWN_NOT_INSTALLED
path=UNKNOWN_NOT_INSTALLED
module_sha256=UNKNOWN_NOT_INSTALLED
distribution_inventory_sha256=UNKNOWN_NOT_INSTALLED
```

No alternate parser was sought or selected.

```text
tool_capability_resolution_status=DEFERRED
in_place_tool_resolution_allowed=false
```

## PDF native-text extractor candidate

```text
tool=pdftotext
provider=Poppler
status=UNAVAILABLE_NOT_INSTALLED
version=UNKNOWN_NOT_INSTALLED
path=UNKNOWN_NOT_INSTALLED
binary_sha256=UNKNOWN_NOT_INSTALLED
dynamic_library_inventory=UNKNOWN_NOT_INSTALLED
```

No alternate extractor, OCR tool, or PDF library was sought or selected.

```text
tool_capability_resolution_status=DEFERRED
in_place_tool_resolution_allowed=false
```

## macOS atomic no-replace primitive

```text
sdk_path=/Library/Developer/CommandLineTools/SDKs/MacOSX.sdk
header_path=/Library/Developer/CommandLineTools/SDKs/MacOSX.sdk/usr/include/sys/stdio.h
header_raw_sha256=a8078ae1cba1a46a66d0de6fe7f13bbc969cdb7e78fc2d4b9a5c5cdaaf16126b
RENAME_EXCL_value=0x00000004
renameatx_np_declaration_present=true
renameatx_np_minimum_macos=10.12
runtime_symbol_present=true
runtime_symbol_library=/usr/lib/system/libsystem_kernel.dylib
runtime_symbol_library_raw_sha256=992f9cd099ae10c63b1178e747631c01691d3c7ee6a382fae476a7d8a41ca280
runtime_capability_tested=false
```

Symbol and header presence is inventory evidence only; atomic semantics remain `NOT_RUN`.

Any later available tool identity requires a new versioned successor root and
new independent review. This file is not an execution result.

```text
single_use_runtime_enforcement=NOT_IMPLEMENTED_NOT_AUTHORIZED
```
