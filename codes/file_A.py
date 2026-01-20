#Read line by line
f = "ahmadrufai.txt"
with open(f) as doc:
    for a in doc:
        print(a)
        print(a.rstrip())
        
#working outside the 'with block'
with open(f) as doc:
    L = doc.readlines()
    
for l in L:
    print(l.rstrip())
    
    
#working with content
f = "ahmadrufai.txt"
with open(f) as doc:
    L = doc.readlines()
    
wsp = ''
for l in L:
    #wsp += l.rstrip()
    wsp += l.strip()
    
print(wsp)               
print(len(wsp))