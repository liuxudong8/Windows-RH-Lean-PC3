p = r'C:\proj2\_rh14_zeroside\_plot93.py'
s = open(p, encoding='utf-8').read()
s = s.replace("b.text(0,FLOOR*1.35,'0/286',ha='center',fontsize=9,color='#1f4e79',fontweight='bold')",
              "b.text(0,FLOOR*2.6,'0/286',ha='center',fontsize=9,color='#1f4e79',fontweight='bold')")
s = s.replace("b.text(1,FLOOR*1.35,'0/166',ha='center',fontsize=9,color='#c8791b',fontweight='bold')",
              "b.text(1,FLOOR*2.6,'0/166',ha='center',fontsize=9,color='#c8791b',fontweight='bold')")
s = s.replace("b.text(0.02,0.045,'\u79e9 2 \u5c42\u6df1\u8272\u67f1\u7f6e\u4e8e\u5750\u6807\u4e0b\u9650\uff1b\u5408\u8ba1 0/452\uff0c\\n\u82e5\u771f\u5b9e\u7387 5%\uff0c\u51fa\u73b0 0 \u7684\u6982\u7387\u4e3a 2E\u22129',\n       transform=b.transAxes,fontsize=7.5)",
              "b.text(0.03,0.80,'\u79e9 2 \u5c42\u67f1\u7f6e\u4e8e\u5750\u6807\u4e0b\u9650\uff1b\u4e24\u66f2\u7ebf\u5408\u8ba1 0/452\uff0c\\n\u82e5\u771f\u5b9e\u7387 5%\uff0c\u51fa\u73b0 0 \u7684\u6982\u7387\u4e3a 8E\u221211',\n       transform=b.transAxes,fontsize=7.5,va='top')")
s = s.replace("b.annotate('\u79e9 2 \u5c42 95% \u4e0a\u754c 2.3%',xy=(0.5,2.3),xytext=(0.5,6.5),ha='center',fontsize=7.5,",
              "b.annotate('\u79e9 2 \u5c42 95% \u4e0a\u754c 2.3%',xy=(0.55,2.3),xytext=(1.1,7.0),ha='center',fontsize=7.5,")
open(p,'w',encoding='utf-8').write(s)
print('patched')
