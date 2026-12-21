# XSS_iN_tHe_Web

### Challenge Information

| **Title**                |  XSS_iN_tHe_Web                                     |
| ------------------------ | ------------------------------------------------------- |
| **Category**             | web                                                     |
| **Description**          | `We found an exposed enpoint on the XSS's server. They use it to manage their agents database but it seems that we can't get any valuable information without admin access to the application...`                                                                              |
| **Author**               | Daresse (Thomas Hernandez)                                               |
| **Difficulty (/10)**     | flag 1 : 4/10  ... flag 2 : 6.5/10                                                       |
| **Is Remote**            | Yes                                                     |
| **Has attachments**      | No                                                      |
| **Estimated solve time** | ~ 2h (45min flag 1 ;   1h15 flag 2 )                                                 |
| **Solve instructions**   | Check /solve/solve.md                              |
| **Flags**                 | **flag 1 : `THC{W1tH_eYe5_Wid3_0p3ns_WesTANd}`**  <br>**flag 2: `THC{Th3_R1ght3ous_S1d3_0f_JinJa}`**     |


### Architecture
The challenge is in two part and both parts emphases on the hacker's ability to use to tools he has to get as much infos on the system as possible.

##### Only one endpoint needed: 
- http://ip@:port

### Requirements : 1 instance per team cause a team could break the chall. If chall broken just run the docker again or the flask server again should fix.

### NB. this challenge is doable using only a browser, no other tool needed

### The solve in this repo is not up to date and was just minimal informations to help solve the challenge. [see the official writeup on my website](https://daresse.github.io/posts/xssintheweb/)

