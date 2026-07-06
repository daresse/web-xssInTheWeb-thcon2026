### First flag : sqli 

###### step 1 : modify input type/ manipulate param in url / in request using proxy to inject code 

###### step 2 : query the db system ( there are technics to identify dbms but here we use sqlite which is pretty common so guessable)
?id=1+UNION+select+type%2C+name+from+sqlite_schema+--+--++

###### step 3 : get username and password for admin account by querying username and password from adminDBtable

- this info is guessable but we can also dig in the sqlite_schema table to get the column names

?id=1+UNION+select+username%2C+password+from+adminDBtable+--+--++

### second flag : see other files in the solve directory

###### step 1 : identify jinja using payload injection in the add agent input
- payload is interpreted in view result the agent has to be queried  by legitimately using the input from flag1 

###### step 2 : get a list of the available classes on jinja

- see payload in ./get_all_accessible_classesSSTI file 

###### step 3 : read the flag using the critical class 

- using a python script (or counting or probably 2 pipes in a bash command) we can get the index of the vulnerable class and then using it to read the file which is in the . directory (next to app.py) see ./payloadSSTI might need to add instruction on what file to read and where  it is (might just add the flag in the app.py source as a "common sense" difficulty layer) (if you're attacking an app and get access to the source read it)

###### nb : for more details see hacktricks page on SSTIs 
