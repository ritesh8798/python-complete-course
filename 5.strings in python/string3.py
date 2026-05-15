url = ["https://web.whatsapp.com/","https://www.hotstar.com/in","https://www.youtube.com/","https://www.jiocinema.com/sports"]
for i in url:
    urls = i.lstrip('htps:/')
    print(urls)
print()

for i in url:
    urls = i.lstrip("htps:/web")
    print(urls)
print()

for j in url:
    urls = j.rstrip("sportincm/")
    print(urls)
print()

for i in url:
    urls = i.strip("htps:/weborincm")
    print(urls)
