SECTIONS{ .text : { *(.text.a) *(.text*) *(.rodata*) *(.data*) } /DISCARD/ : { *(.ARM*) *(.comment) *(.note*) } }
