; ROSEL Spectrum A8 / ATtiny13-20SU / nominal 1.2 MHz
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
    ldi r20, 1
    ldi r21, 31
cross0:
    ldi r22, 9
frame0:
    ldi r16, 14
    out 24, r16
    rcall short21
    ldi r16, 13
    out 24, r16
    rcall short20
    dec r22
    brne frame0
    inc r20
    dec r21
    brne cross0
    ldi r20, 1
    ldi r21, 31
cross1:
    ldi r22, 9
frame1:
    ldi r16, 13
    out 24, r16
    rcall short21
    ldi r16, 11
    out 24, r16
    rcall short20
    dec r22
    brne frame1
    inc r20
    dec r21
    brne cross1
    ldi r20, 1
    ldi r21, 31
cross2:
    ldi r22, 9
frame2:
    ldi r16, 11
    out 24, r16
    rcall short21
    ldi r16, 7
    out 24, r16
    rcall short20
    dec r22
    brne frame2
    inc r20
    dec r21
    brne cross2
    ldi r20, 1
    ldi r21, 31
cross3:
    ldi r22, 9
frame3:
    ldi r16, 7
    out 24, r16
    rcall short21
    ldi r16, 14
    out 24, r16
    rcall short20
    dec r22
    brne frame3
    inc r20
    dec r21
    brne cross3
    rjmp run
short20:
    mov r17, r20
pwm20:
    ldi r18, 19
us20:
    dec r18
    brne us20
    dec r17
    brne pwm20
    ret
short21:
    mov r17, r21
pwm21:
    ldi r18, 19
us21:
    dec r18
    brne us21
    dec r17
    brne pwm21
    ret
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
