from PyQt6 import uic,QtWidgets
import subprocess  
import os

#Funções de redes
def funcao(windows,linux):
    '''Função criada pra evitar repetições de varias linhas deixando o código mais limpo, 
    colocando colocando como as variáveis os camandos de linha equivalente primeiramente 
    para o SO Windows e depois do SO Linuxs'''
    if os.name=='nt':
        '''O "os.name" serve para identificar o SO.
           Se o SO identificado for o Windows ele tentara rodar o comando coms os paramentos 
           atribuidos a primeira variável, como por exemplo "ipconfig", igualmente como no cli 
           e o resultado será amostrado na tela.
           Se algo impedir um erro será amostrado na tela como resultado'''
        try:
            result = subprocess.run(windows, capture_output=True, text=True,shell=True)
            resultado=(result.stdout)
        except Exception as e:
            resultado=e
    elif os.name=='posix':
        '''Se o SO identificado for o Linux ele tentara rodar o comando coms os paramentos 
           atribuidos a primeira variável, como por exemplo "ipconfig", igualmente como no cli 
           e o resultado será amostrado na tela.
           Se algo impedir um erro será amostrado na tela como resultado'''
        try:
            result = subprocess.run(linux, capture_output=True, text=True,shell=True)
            resultado=(result.stdout)
        except Exception as e:
            resultado=e
    else:
        '''Se o sistema identificado não for nem o Windows e nem o Linux na tela será exibido a frase
        de que o programa não foi implementado para o sistema (no momento feito só para windows e Linux
        mais por ser os sistemas mais utilizados, porém implementações serão facilmente inclusas)'''
        resultado='Não implementado para este sistema'
    tela.Result.setText(resultado)

def funcaoip(windows,linux):
    '''Função criada pra ser usada em conjunto com endereço ip ou nome de domínio e para evitar 
    repetições de varias linhas deixando o código mais limpo, colocando como as variáveis os camandos 
    de linha equivalente primeiramente para o SO Windows e depois do SO Linuxs'''
    try:
        '''Funciona que nem a função anterior mas com a checagem de IP.'''
        ip=tela.Txt_Ip.text()
        '''A função ira checar se foi digitado um ip ou site na tela do programa e checará se não está vazia.'''
        if ip=='':
            '''Se estiver vazia retornara uma frase para inserir um nome de Site ou IP.'''
            tela.Result.setText('Digite Um Ip/Site para utilizar esse comando.')          
        else:
            '''Se não estiver vazia o programa ira adicionar IP ao comando aicionado na varivel,
              retornando um erro igual como no comando original se for o caso de digitar algo inválido.'''
            if os.name=='nt':
                try:
                    result = subprocess.run(windows+' '+ip, capture_output=True, text=True,shell=True)
                    resultado=(result.stdout)
                except Exception as e:
                    resultado=e
            elif os.name=='posix':
                try:
                    result = subprocess.run(linux+' '+ip, capture_output=True, text=True,shell=True)
                    resultado=(result.stdout)
                except Exception as e:
                    resultado=e
            else:
                resultado='Não implementado para este sistema'
    except Exception as e:
        resultado=e
    tela.Result.setText(resultado)

def ipConfig()->str:
    '''Esta é uma função que retornará as configurações de Ip do dispositivo'''
    funcao('ipconfig','ipconfig')

def arp()->str: 
    '''Esta é uma função que retornará a tabela ARP do dispositivo'''
    funcao("arp -a","arp -a")

def netstatano()->str:
    '''Função usada para exibir uma lista de todas as conexões de rede ativas e portas em estado de escuta, juntamente com o ID do Processo (PID) associado a cada uma delas.'''
    funcao('netstat -ano','ss -anp')

def route()->str:
    '''Função usada para exibir a tabela de roteamento IP ativa, mostrando as rotas para diferentes redes'''
    funcao("route print","route")

def ping()->str:
    '''Função usada para testar a conectividade entre o seu computador e um site ou outro dispositivo na rede.'''
    funcaoip('ping','ping')

def tracert()->str:
    '''Função usada para rastrear o caminho dos pacotes de dados entre o computador e um destino na rede, mostrando cada roteador intermediário e o tempo de resposta para chegar a cada um deles.'''
    funcaoip('tracert','traceroute')

def nslookup()->str:
    '''Função usada para consultar servidores de DNS e obter informações sobre domínios, e seus endereços IP'''
    funcaoip('nslookup','nslookup')

log = QtWidgets.QApplication([])
tela= uic.loadUi('main.ui')

'''Configuração de cada botão com suas devidas funções'''
tela.Bt_IpConfig.clicked.connect(ipConfig)
tela.Bt_Arp.clicked.connect(arp)
tela.Bt_NetStat.clicked.connect(netstatano)
tela.Bt_Route.clicked.connect(route)
tela.Bt_Ping.clicked.connect(ping)
tela.Bt_Tracert.clicked.connect(tracert)
tela.Bt_Nslookup.clicked.connect(nslookup)

tela.show()
log.exec()
tela.Bt_Nslookup.clicked.connect(nslookup)

tela.show()

log.exec()
