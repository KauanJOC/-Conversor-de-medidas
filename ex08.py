#conversor de medidas
print('1.Quilometros \n2.metros \n3.centimetros \n4.milimetros')

tip1 = input('Escolha sua opção (1,2,3,4): ')
value = float(input('Digite sua medida: '))

print('**ATENÇÃO! Não escolha a mesma medida da anterior!**\n1.Quilometros \n2.metros \n3.centimetros \n4.milimetros')
tip2 = input('Escolha sua opção (1,2,3,4): ')

if tip1 == tip2:
    print ('Você não selecionou opções distintas!')
elif tip1 == '1' and tip2 == '2':
    kmet = value*1000
    print('{} METROS'.format(kmet))
elif  tip1 == '1' and tip2 == '3':
    kcen = value*100000
    print('{} CENTIMETROS'.format(kcen))
elif  tip1 == '1' and tip2 == '4':
    kmil = value*1000000
    print('{} MILIMETROS'.format(kmil))
elif tip1 == '2' and tip2 == '1':
    mkm = value/1000
    print('{} QUILOMETROS'.format(mkm))
elif  tip1 == '2' and tip2 == '3':
    mcen = value*100
    print('{} CENTIMETROS'.format(mcen))
elif  tip1 == '2' and tip2 == '4':
    mmil = value*1000
    print('{} MILIMETROS'.format(mmil))
elif tip1 == '3' and tip2 == '1':
    cmkm = value/100000
    print ('{} QUILOMETROS'.format(cmkm))
elif tip1 == '3' and tip2 == '2':
    cmet = value/100
    print ('{} METROS'.format(cmet))
elif tip1 == '3' and tip2 == '4':
    cmil = value*10
    print ('{} MILIMETROS'.format(cmil))
elif tip1 == '4' and tip2 == '1':
    mmkm = value/1000000
    print ('{} QUILOMETROS'.format(mmkm))
elif tip1 == '4' and tip2 == '2':
    mmm = value/1000
    print ('{} METROS'.format(mmm))
elif tip1 == '4' and tip2 == '3':
    mmcm = value/10
    print ('{} CENTIMETROS'.format(mmcm))
else:
    print('raaaaaaapaz')