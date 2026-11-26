pip nedir ? (paket indirici)
Python'un kendi içinde gelen kodlar (örneğin os, sys) zaten kuruludur. Ama pandas, numpy gibi başkalarının yazdığı kütüphaneler yoksa, pip bunları internetten (PyPI adlı paket deposundan) indirip kurar.

pip list kurulu kutuphaneleri gösterir
wich python. 

sys.base_prefix =  Python'un asıl kurulu olduğu yer, yani global Python. Sanal ortam olsa da değişmez.

sys.prefix: Şu an kullandığın Python'un ana klasörü. Sanal ortamdaysan lab_env klasörüne işaret eder, değilsen global ile aynıdır.

site.getsitepackages() aktif python paket klasorlerin yolu 
['/Users/alexandra/Desktop/python_all/python-module-5bis/venvv/lib/python3.12/site-packages']  

os.path.basename = yolun son parcası

Poetry, Python projelerini yönetmek için bir araç. pip sadece paket kurar, Poetry ise projenin tamamını yönetir.bu reis  inmeden once gider ve toml dosyasını okur

importlib.import_module = modulkurulu mu kurulu değils hata fırlatır

join  joinler liste içini

poerty ile yplmak utundur çunlu surum farkı yaşamayız
 getattr = oznenin o değere karşılık gelen şeyi alır str döndürür olmazsa hata 