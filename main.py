from PyQt5 import uic,QtWidgets
import subprocess  
import os

#Funções de redes

def comando(cli_windows:str,cli_linux:str,ip:bool)->str:
    '''Função criada pra ser usada para evitar repetições de varias linhas deixando o código mais limpo,
        colocando como as variáveis os camandos de linha equivalente primeiramente para o SO Windows e depois
        do SO Linuxs e se o comando necessita ou não de ip usando os valores booleanos True ou False'''
    endereco=tela.Txt_Ip.text()
    if ip==True and endereco=='':
        '''Se o campo de endereço estiver vazia e for necessário atribuir um ip/site retornara uma frase
          para inserir o nome de Site ou IP.'''
        resultado='Digite Um Ip/Site para utilizar esse comando.'
    
    else:
        '''se não for necessário ip o campo endereço será limpo para não ocorrer erros no comando'''
        if ip==False:
            endereco=''

        '''Aqui os comandos são criados. Se o comando precisar de IP para funcionar nenhum endereço vazio 
            será aceito. Se não precisar de IP ja esta configurado para o endereço ser vazio e assim não 
            causar erros ao código'''
        if os.name=='nt':
            try:
                result = subprocess.run(cli_windows+' '+endereco, capture_output=True, text=True,shell=True)
                resultado=(result.stdout)
            except Exception as e:
                resultado=e
        elif os.name=='posix':
            try:
                result = subprocess.run(cli_linux+' '+endereco, capture_output=True, text=True,shell=True)
                resultado=(result.stdout)
            except Exception as e:
                resultado=e
        else:
            resultado='Não implementado para este sistema'
    '''Após realizar todos o comando de linhas o resultado serpá mostrada na ui do programa'''
    tela.Result.setText(resultado)

def ipConfig()->str:
    '''Esta é uma função que retornará as configurações de Ip do dispositivo'''
    comando('ipconfig','ipconfig',False)

def arp()->str: 
    '''Esta é uma função que retornará a tabela ARP do dispositivo'''
    comando('arp -a','arp -a',False)

def netstatano()->str:
    '''Função usada para exibir uma lista de todas as conexões de rede ativas e portas em estado de escuta, juntamente com o ID do Processo (PID) associado a cada uma delas.'''
    comando('netstat -ano','ss -anp',False)

def route()->str:
    '''Função usada para exibir a tabela de roteamento IP ativa, mostrando as rotas para diferentes redes'''
    comando('route print','route',False)

def ping()->str:
    '''Função usada para testar a conectividade entre o seu computador e um site ou outro dispositivo na rede.'''
    comando('ping','ping',True)

def tracert()->str:
    '''Função usada para rastrear o caminho dos pacotes de dados entre o computador e um destino na rede, mostrando cada roteador intermediário e o tempo de resposta para chegar a cada um deles.'''
    comando('tracert','traceroute',True)

def nslookup()->str:
    '''Função usada para consultar servidores de DNS e obter informações sobre domínios, e seus endereços IP'''
    comando('nslookup','nslookup',True)

log = QtWidgets.QApplication([])
tela= uic.loadUi('main.ui')

'''Configuração de cada botão com suas devidas funções'''
tela.Bt_IpConfig.clicked.connect(ipConfig)
tela.Bt_Arp.clicked.connect(arp)
tela.Bt_NetStat.clicked.connect(netstatano)
tela.Bt_Route.clicked.connect(route)
tela.Bt_Ping.clicked.connect(ping)
tela.Bt_Tracert.clicked.connect(tracert) #pode demorar um pouco enquanto o comando esta testando as rotas 
                                         # ate o endereço
tela.Bt_Nslookup.clicked.connect(nslookup)

tela.show()
log.exec()