from lgf import *
F='/tmp/rr_field_%s.ss'
J={
 'mail1':dict(script=b''.join(b'\x44'+h16(199+k)+h16(1) for k in range(12))+b'\x02',plan='..!',mx=3,save='/tmp/lg_mail.ss'),
 'mbag':dict(st='/tmp/lg_mail.ss',plan='SDDDDA..RRRRRRR!',mx=40),
 'pb1':dict(script=sv(0x8004,1)+sp(164)+b'\x27\x02',plan='AAAA',default='BA',mx=36,step=30,save='/tmp/lg_pb.ss'),
 'pbu':dict(st='/tmp/lg_pb.ss',plan='BBBBSDDDDARDDDDDDDA..A.!',mx=40),
 'mg':dict(st='/tmp/lg_mail.ss',plan='SDDDDARR'+'DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD'+'!',mx=60),
}
if __name__=='__main__':
    for t in sys.argv[1:]:film(t,**J[t])
