"""Small two-pass AVR subset encoder. Outputs AVR assembly and Intel HEX."""
import os,sys,struct
def encode(code):
 labels={}; inst=[]
 for line in code.splitlines():
  a=line.split(';')[0].strip()
  if not a or a.startswith('.'):continue
  if a.endswith(':'):labels[a[:-1]]=len(inst)
  else:inst.append(a.replace(',',' ').split())
 def val(x):return int(x.removeprefix('r'),0)
 words=[]
 for pc,(op,*args) in enumerate(inst):
  if op in ['rjmp','rcall','brne']:
   off=labels[args[0]]-pc-1
   if op=='brne':assert -64<=off<64;w=0xf401|((off&127)<<3)
   else:w=(0xc000 if op=='rjmp' else 0xd000)|(off&4095)
  elif op=='mov':
   a,b=map(val,args);w=0x2c00|(a<<4)|(b&15)|((b&16)<<5)
  elif op=='out':
   a,b=map(val,args);w=0xb800|(a&15)|((a&48)<<5)|(b<<4)
  elif op=='ldi':
   a,b=map(val,args);assert 16<=a<=31 and b<=255;w=0xe000|((b&240)<<4)|((a-16)<<4)|(b&15)
  elif op in ['inc','dec']:
   w=(0x940a if op=='dec' else 0x9403)|(val(args[0])<<4)
  elif op in ['sbis','sbic']:
   a,b=map(val,args);w=(0x9b00 if op=='sbis' else 0x9900)|(a<<3)|b
  else:w={'ret':0x9508,'reti':0x9518,'sleep':0x9588,'cli':0x94f8,'sei':0x9478}[op]
  words.append(w)
 assert len(words)<=512
 return words,labels
def verify(binary,lab,key):
 regs=[0]*32;ports=[0]*64;stack=[];pc=0;z=0;seq=[];asleep=False
 ports[22]=16
 for _ in range(4000000):
  if pc==lab['delay']:pc=stack.pop();continue
  w=binary[pc];pc+=1;rr=(w>>4)&31;op=w>>12
  if op==14:regs[16+(rr&15)]=(w&15)|((w>>4)&240)
  elif w&0xfc00==0x2c00:regs[rr]=regs[(w&15)|((w>>5)&16)]
  elif w&0xf800==0xb800:
   port=(w&15)|((w>>5)&48);ports[port]=regs[rr]
   if port==24:seq.append(ports[port]&15)
  elif op in [12,13]:
   if op==13:stack.append(pc)
   pc+=((w&4095)^2048)-2048
  elif w&0xfe0f in (0x9403,0x940a):
   regs[rr]=(regs[rr]+(1 if w&15==3 else -1))&255;z=regs[rr]==0
  elif w&0xfc07==0xf401:
   if not z:pc+=(((w>>3)&127)^64)-64
  elif w==0x9508:pc=stack.pop()
  elif w in (0x94f8,0x9478):pass
  elif w==0x9588:
   if asleep:break
   asleep=True;ports[22]=0
  elif w>>8 in (0x99,0x9b):
   if bool(ports[(w>>3)&31]&(1<<(w&7)))==(w>>8==0x9b):pc+=1
  else:raise ValueError(w)

  if pc==lab['run'] and len(seq)>2:break
 else:raise RuntimeError('timeout')
 assert ports[23]==15 and not stack and not asleep
 assert seq[0]==15 and set(seq[1:])=={14,13,11,7}
 assert len(seq)==(9 if key else 2233)
 return f'Flash {len(binary)*2} / 1024 bytes. GPIO trace ({len(seq)} writes) OK. Delay subroutine skipped. Continuous active-low. SW1 cuts system supply. No hardware testing.'
def build(name):
 key=name!='Spectrum';f=[]
 def emit(op):f.append('    '+op)
 def label(n):f.append(n+':')
 def write(port,v):emit(f'ldi r16, {v}');emit(f'out {port}, r16')
 def wait(t):emit(f'ldi r19, {t}');emit('rcall delay')
 f.extend(['; ROSEL '+name+' B8 / ATtiny13-20SU / nominal 1.2 MHz','; Port B bits 0..3 = light groups. SW1 controls VSYS mechanically. PB4 pulled down.','.device ATtiny13','.cseg','.org 0'])
 emit('rjmp reset')
 for k in range(9):emit('reti')
 label('reset');emit('cli');write(0x3d,0x9f);write(8,128)

 write(24,15);write(23,15)
 if key:
  label('run')
  seq=[0,1,3,2,0,1,3,2] if name.startswith('Pulse') else [0,1,2,3,0,1,2,3]
  for l in seq:
   write(24,15-(1<<l));wait(18 if name.startswith('Pulse') else 13)
  emit('rjmp run')
 else:
  label('run')
  for k in range(4):
   emit('ldi r20, 1');emit('ldi r21, 31');label(f'cross{k}');emit('ldi r22, 9');label(f'frame{k}')
   for r,bit in [(21,k),(20,(k+1)%4)]:
    write(24,15-(1<<bit))
    emit('rcall short'+str(r))
   emit('dec r22');emit(f'brne frame{k}');emit('inc r20');emit('dec r21');emit(f'brne cross{k}')
  emit('rjmp run')
  for r in [20,21]:
   label('short'+str(r));emit(f'mov r17, r{r}');label('pwm'+str(r));emit('ldi r18, 19');label('us'+str(r));emit('dec r18');emit('brne us'+str(r));emit('dec r17');emit('brne pwm'+str(r));emit('ret')
 label('delay');emit('ldi r17, 16');label('ms');emit('ldi r18, 249');label('inner');emit('dec r18');emit('brne inner');emit('dec r17');emit('brne ms');emit('dec r19');emit('brne delay');emit('ret')
 code='\n'.join(f)+'\n';words,labels=encode(code);result=verify(words,labels,key)
 dr=os.path.join(os.path.dirname(os.path.abspath(__file__)),name,'Firmware')+'/';os.makedirs(dr,exist_ok=True)
 open(dr+name+'.asm','w').write(code)
 data=struct.pack('<%dH'%len(words),*words);out=[]
 for o in range(0,len(data),16):
  block=data[o:o+16];msg=struct.pack('>BHB',len(block),o,0)+block
  out.append(':'+msg.hex().upper()+'%02X'%(-sum(msg)&255))
 out.append(':00000001FF')
 assert all(sum(bytes.fromhex(t[1:]))%256==0 for t in out)
 open(dr+name+'.hex','w').write('\n'.join(out)+'\n')
 open(dr+'test.txt','w').write(result+'\n')
 print(name,result)
if __name__=='__main__':
 for n in ('Pulse','Orbit','Spectrum'):build(n)
