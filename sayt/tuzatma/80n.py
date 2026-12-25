for i in range(1, 6):
    ochir('1.%d' % i, 'shart', "**%d-savol:** " % i)
for i in range(1, 6):
    almash('1.%d' % i, 'yechim', "%d\\. " % i if i not in (3,) else "3\\.", "")
for i in range(1, 8):
    ochir('6.%d' % i, 'shart', "%d\\. " % i)
yechim('6.1', "Kondensatsiya: benzaldegid va malon kislotadan (CO~2~ ajralishi bilan) A hosil bo'ladi.\n\nA: {{smi:OC(=O)/C=C/c1ccccc1|trans-3-fenilpropen kislota (dolchin kislota)}}")
yechim('6.2', "A ning katalitik gidrogenlanishi B ni beradi.\n\nB: {{smi:OC(=O)CCc1ccccc1|3-fenilpropan kislota}}")
for r in ('6.3', '6.4', '6.5', '6.6', '6.7'):
    almash(r, 'yechim', "%s\\. " % r[2], "")
almash('4.c', 'yechim', "Har doim ikkita (e) ga qarang): 1 dan 4 gacha", "Har doim ikkita (e) bandiga qarang; C ning stereoizomerlari 1 dan 4 gacha raqamlangan).")
almash('2.c', 'yechim', "K~x~ = K~p~ = K~c~ (o'lchamsiz)", "K~x~ = K~p~ = K~c~ = 0.703 (o'lchamsiz)")
almash('4.d', 'shart', "c) ga bergan", "Oldingi (4.c) savolga bergan")
