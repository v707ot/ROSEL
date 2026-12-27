; ROSEL Orbit B8 / ATtiny13-20SU / nominal 1.2 MHz
; Port B bits 0..3 = light groups. SW1 controls VSYS mechanically. PB4 pulled down.
.device ATtiny13
.cseg
.org 0
    rjmp reset
    reti
    reti
    reti
    reti
    reti
    reti
    reti
    reti
    reti
reset:
    cli
    ldi r16, 159
    out 61, r16
    ldi r16, 128
    out 8, r16
    ldi r16, 15
    out 24, r16
    ldi r16, 15
    out 23, r16
run:
    ldi r16, 14
    out 24, r16
    ldi r19, 13
    rcall delay
    ldi r16, 13
    out 24, r16
    ldi r19, 13
    rcall delay
    ldi r16, 11
    out 24, r16
    ldi r19, 13
    rcall delay
    ldi r16, 7
    out 24, r16
    ldi r19, 13
    rcall delay
    ldi r16, 14
    out 24, r16
    ldi r19, 13
    rcall delay
    ldi r16, 13
    out 24, r16
    ldi r19, 13
    rcall delay
    ldi r16, 11
    out 24, r16
    ldi r19, 13
    rcall delay
    ldi r16, 7
    out 24, r16
    ldi r19, 13
    rcall delay
    rjmp run
delay:
    ldi r17, 16
ms:
    ldi r18, 249
inner:
    dec r18
    brne inner
    dec r17
    brne ms
    dec r19
    brne delay
    ret
