p = r'C:\proj2\_rh14_zeroside\_plot92.py'
s = open(p, encoding='utf-8').read()
old = "= 9.5E\u2212123',"
new = "= 9.5E\u2212123\\n\u7ea2\u65b9\u5757\u7f6e\u4e8e\u5750\u6807\u4e0b\u9650\uff1b\u7ad6\u7ebf\u4e3a 0 \u4e8b\u4ef6\u7684 3/n \u4e0a\u754c',"
assert old in s, 'pattern missing'
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('patched')
