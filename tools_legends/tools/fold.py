# string first-byte constants folded by the compiler
def fold(M,R,a,first,new,refs4,log):
    n=0
    for r in refs4:
        if r>=0x330000 or r%4:continue
        for o in range(max(0,r-1020)&~1,r,2):
            if M[o+1]>>3!=9 or ((o+4)&~3)+M[o]*4!=r:continue
            rd=M[o+1]&7
            for k in range(o-12,o+14,2):
                if M[k]==first and 0x20<=M[k+1]<=0x27:
                    x=M[k+1]&7
                    if x==rd:continue
                    # strb x,[y,#0] soon, followed by copy loop on rd
                    for q in range(k+2,k+20,2):
                        h=M[q]|M[q+1]<<8
                        if h>>11==0xE and h&7==x and (h>>6)&31==0:
                            # add rd,#1 present
                            if any((M[t]|M[t+1]<<8)==(0x3001|rd<<8) for t in range(o,o+16,2)):
                                if R[k]!=new:R[k]=new;log.append((hex(k),hex(a)));n+=1
                            break
    return n
