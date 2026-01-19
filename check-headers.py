import requests as r 
import os
from res import security_headers 

#def set_proxy(proxy):
 #os.environ["http_proxy"]=proxy

def get_headers(url):
  session=r.session()
  response=session.get(url,verify=False)
  header=(response.headers)
  return header 

def check_headers(header):
  found=[]
  not_found=[]
  security_headers = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options"
]
  
  for h in security_headers :
    if h in header :
      found.append(h)
    else:
      not_found.append(h)
  return found ,not_found




def print_results(found,not_found,filepath) :
  with open(filepath,"w",encoding="utf-8") as f:
    f.write(f"\n[+] Security headers FOUND:")
    for h in found:
        f.write(f" ✔ {h}\n")

    f.write(f"\n[-] Security headers NOT FOUND:")
    for h in not_found:
        f.write(f" ✘ {h}\n")

  print(f"\nResults saved in:{filepath}") 

def main():
    url = input("Print your domain: ")
    folder = r"C:\Users\space net\Desktop\python-projrct"
    os.makedirs(folder, exist_ok=True) 
    filename = url.replace("http://", "").replace("https://", "").replace("/", "_") + "_results.txt"
    filepath = os.path.join(folder, filename)
    filename = url.replace("http://", "").replace("/", "_") + "_results.txt"
    headers = get_headers(url)
    found, not_found = check_headers(headers)
    print_results(found, not_found,filepath)



if __name__=="__main__":
    main()

