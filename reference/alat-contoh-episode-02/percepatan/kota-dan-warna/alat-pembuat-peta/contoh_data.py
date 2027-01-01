dali=dict(dur=9.6,tahan=5.0,wilayah="dali",subjek="Dali",tahun=1253,kata="Dali",
 vo="Take Dali, and Mongol armies could strike the Song from the south as well as the north.",
 sub="Take Dali, and Mongol armies could strike the Song",
 pihak=[dict(id="dali",teks="KINGDOM OF DALI",lonlat=[102.6,24.2],rgb=[54,104,72],mask="dali-1258",kata="Dali",lebar=290),
  dict(id="mongol",teks="MONGOL EMPIRE",lonlat=[95.3,30.3],rgb=[150,45,35],mask="mongol-1258",kata="Mongol"),
  dict(id="song",teks="SONG CHINA",lonlat=[107.6,27.4],rgb=[98,48,104],mask="song-1258",kata="Song",lebar=230)],
 kota={"Dali":"kiri","Shanchan":"kanan","Yongchang":"kiri","Jianchang":"kanan","Chongqing":"kanan","Chengdu":"kanan","Thăng Long":"kiri","Pagan":"kiri","Yongzhou":"kanan","Jingjiang":"kiri"},
 sungai={"Yangtze":[104.2,28.4],"Mekong":[100.35,23.0],"Red":[102.9,23.5]})
karakorum=dict(dur=9.6,tahan=5.0,wilayah="karakorum",subjek="Karakorum",tahun=1251,kata="Mongol",
 vo="In 1251 the Mongol princes gathered to choose a new Great Khan.",sub="contoh peta blok 1",
 pihak=[dict(id="mongol",teks="MONGOL EMPIRE",lonlat=[99.5,51.2],rgb=[150,45,35],mask="mongol-1258",kata="Mongol")],
 kota={"Karakorum":"kanan","Beshbaliq":"kanan"},sungai={})

_ab=dict(id="abbasid",teks="ABBASID CALIPHATE",lonlat=[46.2,33.4],rgb=[40,40,40],mask="abbasid-1258",kata="Persia",lebar=290)
_mg=dict(id="mongol",teks="MONGOL EMPIRE",lonlat=[54.9,34.2],rgb=[150,45,35],mask="mongol-1258",kata="Persia")
_nz=dict(id="nizari",teks="NIZARI ISMAILIS",lonlat=[51.6,35.55],rgb=[40,96,60],lebar=270)
alamut=dict(wilayah="alamut",subjek="Alamut",tahun=1256,span=12,dur=9.6,tahan=5.0,kata="Persia",
 vo="The Nizaris held a chain of castles in the mountains of Persia. For generations, armies had failed to clear them out.",sub="The Nizaris held a chain of castles",
 pihak=[_nz,_mg,_ab],
 kota={"Alamut":"kanan","Lamasar":"kiri","Qazvin":"kiri","Girdkuh":"kanan","Hamadan":"kanan","Ardabil":"kiri","Amol":"kanan","Qom":"kanan"},sungai={})
maymun=dict(alamut,subjek="Maymun-Diz",kata="Hulagu",
 vo="Rukn al-Din bargained for weeks. Hulagu kept coming, until his siege crews stood below Maymun-Diz, the imam's castle.",sub="his siege crews stood below Maymun-Diz",
 pihak=[_nz,dict(_mg,kata="Hulagu"),dict(_ab,kata="Hulagu")],
 kota={"Maymun-Diz":"kanan","Lamasar":"kiri","Qazvin":"kiri","Girdkuh":"kanan","Hamadan":"kanan","Ardabil":"kiri","Qom":"kanan"})
def P(id,teks,ll,rgb,kata,mask=None,**k): return dict(id=id,teks=teks,lonlat=ll,rgb=rgb,kata=kata,mask=mask or id+"-1258",**k)
_M=(150,45,35)
def W(wil,sub,th,vo,pihak,kota,kata,**k):
    return dict(dict(wilayah=wil,subjek=sub,tahun=th,vo=vo,sub="contoh peta "+wil,pihak=[dict(p,rgb=list(p["rgb"])) for p in pihak],kota=kota,kata=kata,sungai={},dur=9.6,tahan=5.0,span=24),**k)
_v="In this part of the map Mongol armies faced their neighbours, and every road was watched."
thang_long=W("thang-long","Thăng Long",1258,_v,[P("dai-viet","DAI VIET",[108.4,17.7],(40,100,90),"part",lebar=230),P("song","SONG CHINA",[111.8,24.0],(98,48,104),"part",lebar=230),P("mongol","MONGOL EMPIRE",[101.0,24.0],_M,"Mongol","mongol-1258-sesudah-dali")],
 {"Thăng Long":"kiri","Dali":"kanan","Shanchan":"kanan","Yongzhou":"kanan","Jingjiang":"kiri","Pagan":"kanan"},"part")
gangdo=W("gangdo","Ganghwa",1258,_v,[P("goryeo","GORYEO",[128.3,36.2],(40,100,90),"part",lebar=210),P("mongol","MONGOL EMPIRE",[121.5,42.0],_M,"Mongol")],
 {"Ganghwa":"kiri","Yanjing":"kanan","Kaiping":"kanan"},"part")
delhi=W("delhi","Delhi",1257,_v,[P("delhi","DELHI SULTANATE",[79.5,25.6],(54,104,72),"part",lebar=280),P("mongol","MONGOL EMPIRE",[70.6,33.6],_M,"Mongol")],
 {"Delhi":"kanan","Lahore":"kanan","Multan":"kanan","Lakhnauti":"kiri"},"part")
akka=W("akka","Acre",1260,_v,[P("mamluk","MAMLUK SULTANATE",[30.5,29.0],(52,120,90),"part",lebar=290),P("mongol","MONGOL EMPIRE",[41.5,36.9],_M,"Mongol","mongol-1258-sesudah-abbasid")],
 {"Acre":"kiri","Cairo":"kiri","Damascus":"kanan","Aleppo":"kanan","Mosul":"kanan","Baghdad":"kiri","Ain Jalut":"kanan","Gaza":"kiri","Iconium":"kanan","Homs":"kanan","Alexandria":"kiri"},"part")
oxford=W("oxford","Oxford",1258,_v,[P("england","ENGLAND",[-1.6,53.4],(54,104,72),"part",lebar=220)],
 {"Oxford":"kiri","London":"kanan","Paris":"kanan","Bristol":"kiri","Rouen":"kanan","Cologne":"kanan","Bruges":"kanan","Nantes":"kiri"},"part")
konstantinopel=W("konstantinopel","Constantinople",1259,_v,[P("latin","LATIN EMPIRE",[27.2,40.0],(98,48,104),"part",lebar=250),P("rum","SULTANATE OF RUM",[33.5,38.6],(40,100,90),"part",lebar=290)],
 {"Constantinople":"kanan","Iconium":"kanan","Thessalonica":"kiri","Athens":"kiri"},"part")
kairo=W("kairo","Cairo",1261,_v,[P("mamluk","MAMLUK SULTANATE",[28.3,27.6],(52,120,90),"part","mamluk-1261",lebar=290,th=1261),P("mongol","MONGOL EMPIRE",[41.3,34.6],_M,"Mongol","mongol-1261",th=1261)],
 {"Cairo":"kiri","Alexandria":"kiri","Acre":"kanan","Damascus":"kanan","Gaza":"kanan","Homs":"kanan","Aleppo":"kanan"},"part")
diaoyu=W("diaoyu","Diaoyu",1259,_v,[P("song","SONG CHINA",[111.5,27.8],(98,48,104),"part",lebar=230),P("mongol","MONGOL EMPIRE",[103.5,34.6],_M,"Mongol","mongol-1258-sesudah-dali")],
 {"Diaoyu":"kanan","Chengdu":"kiri","Chongqing":"kanan","Ezhou":"kanan","Xiangyang":"kanan","Dali":"kanan"},"part")
kholm=W("kholm","Kholm",1259,_v,[P("teutonic","TEUTONIC ORDER",[20.6,54.0],(40,40,44),"part",lebar=280),P("mongol","MONGOL EMPIRE",[32.0,48.2],_M,"Mongol")],
 {"Kholm":"kanan","Kraków":"kiri","Sandomierz":"kiri","Kiev":"kanan","Riga":"kanan","Lviv":"kiri"},"part")
kholm=dict(kholm,kota={"Kholm":"kanan","Kraków":"kiri","Sandomierz":"kiri","Kiev":"kanan","Lviv":"kiri","Königsberg":"kiri"})
ezhou=W("ezhou","Ezhou",1259,_v,[P("song","SONG CHINA",[112.6,26.3],(98,48,104),"part",lebar=230),P("mongol","MONGOL EMPIRE",[110.0,35.0],_M,"Mongol","mongol-1258-sesudah-dali")],
 {"Ezhou":"kanan","Xiangyang":"kiri","Kaifeng":"kanan","Lin'an":"kiri","Tanzhou":"kiri","Chongqing":"kanan","Jingjiang":"kanan"},"part")
sale=W("sale","Salé",1260,_v,[P("castile","CASTILE",[-4.0,39.3],(98,48,104),"part",lebar=220)],{"Salé":"kiri","Seville":"kiri","Fez":"kanan","Marrakesh":"kiri"},"part")
almaliq=W("almaliq","Almaliq",1260,_v,[P("mongol","MONGOL EMPIRE",[84.5,47.6],_M,"Mongol","mongol-1261",th=1261)],{"Almaliq":"kanan","Kashgar":"kanan","Beshbaliq":"kiri"},"part")
siena=W("siena","Siena",1260,_v,[],{"Siena":"kiri","Florence":"kanan","Venice":"kanan","Genoa":"kiri","Rome":"kanan","Naples":"kanan","Milan":"kiri"},"part")
terek=W("terek","Derbent",1262,_v,[P("mongol","MONGOL EMPIRE",[50.8,46.3],_M,"Mongol","mongol-1261",th=1261)],{"Derbent":"kanan","Tiflis":"kiri","Sarai":"kiri","Shamakhi":"kanan","Kutaisi":"kiri","Baku":"kanan"},"part",pusat=[45.5,43.6])
tiflis=W("tiflis","Tiflis",1258,_v,[P("mongol","MONGOL EMPIRE",[50.5,37.3],_M,"Mongol"),P("rum","SULTANATE OF RUM",[36.6,39.6],(40,100,90),"part",lebar=290)],{"Tiflis":"kanan","Kutaisi":"kiri","Derbent":"kanan","Tabriz":"kanan","Trebizond":"kiri","Kars":"kiri"},"part")
durbe=W("durbe","Durbe",1260,_v,[P("teutonic","TEUTONIC ORDER",[25.0,58.2],(40,40,44),"part",lebar=280),P("mongol","MONGOL EMPIRE",[31.0,53.6],_M,"Mongol")],{"Durbe":"kiri","Riga":"kanan","Novgorod":"kiri","Pskov":"kanan","Königsberg":"kiri","Memel":"kiri"},"part")
islandia=W("islandia","Þingvellir",1264,_v,[P("iceland","ICELAND",[-18.0,64.9],(98,48,104),"part","iceland-1264",th=1264,lebar=220)],{"Þingvellir":"kiri","Skálholt":"kanan"},"part")
kaiping=W("kaiping","Kaiping",1260,_v,[P("mongol","MONGOL EMPIRE",[110.5,46.0],_M,"Mongol")],{"Kaiping":"kanan","Yanjing":"kiri","Ganghwa":"kiri"},"part")
kamarupa=W("kamarupa","Lakhnauti",1257,_v,[P("delhi","DELHI SULTANATE",[84.6,24.9],(54,104,72),"part",lebar=280),P("mongol","MONGOL EMPIRE",[95.5,30.6],_M,"Mongol")],{"Lakhnauti":"kiri","Dali":"kanan","Yongchang":"kiri","Pagan":"kiri"},"part",pusat=[91.74,26.18])
novgorod=W("novgorod","Novgorod",1257,_v,[P("teutonic","TEUTONIC ORDER",[24.5,58.6],(40,40,44),"part",lebar=280),P("mongol","MONGOL EMPIRE",[37.5,56.0],_M,"Mongol")],{"Novgorod":"kanan","Pskov":"kiri","Vladimir":"kiri","Riga":"kiri"},"part")
palermo=W("palermo","Palermo",1258,_v,[P("latin","LATIN EMPIRE",[23.0,38.6],(98,48,104),"part",lebar=250)],{"Palermo":"kiri","Messina":"kanan","Naples":"kanan","Rome":"kanan","Siena":"kiri","Athens":"kanan"},"part")
