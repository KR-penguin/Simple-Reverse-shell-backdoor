import  wexpect 
child  =  wexpect .spawn ( 'cmd.exe' ) 
child .expect ( ' >' ) 
child .sendline ( 'ls ' ) 
child .expect ( ' > ' ) 
print ( child .before ) 
child .sendline ( ' exit ' )