from PyQt6 import uic,QtWidgets
import subprocess  

#Funções de redes
def ipConfig():
    result = subprocess.run('ipconfig', capture_output=True, text=True, shell=True)
    resultado=(result.stdout)
    tela.Result.setText(resultado)

def arp():
    result = subprocess.run('arp -a', capture_output=True, text=True, shell=True)
    resultado=(result.stdout)
    tela.Result.setText(resultado)
    
def netstatano():
    result = subprocess.run('netstat -ano', capture_output=True, text=True, shell=True)
    resultado=(result.stdout)
    tela.Result.setText(resultado)
    
def route():
    result = subprocess.run('route print', capture_output=True, text=True, shell=True)
    resultado=(result.stdout)
    tela.Result.setText(resultado)
    
def ping():
    ip=tela.Txt_Ip.text()
    if ip=='':
        tela.Result.setText('Digite Um Ip/Site para utilizar esse comando.')
    else:
        result = subprocess.run('ping '+ip, capture_output=True, text=True, shell=True)
        resultado=(result.stdout)
        tela.Result.setText(resultado)
        
def tracert():
    ip=tela.Txt_Ip.text()
    if ip=='':
        tela.Result.setText('Digite Um Ip/Site para utilizar esse comando.')
    else:
        result = subprocess.run('tracert '+ip, capture_output=True, text=True, shell=True)
        resultado=(result.stdout)
        tela.Result.setText(resultado)
        
def nslookup():
    ip=tela.Txt_Ip.text()
    if ip!='':
        result = subprocess.run('nslookup '+ip, capture_output=True, text=True, shell=True)
        resultado=(result.stdout)   
    else:
       resultado='Digite Um Ip/Site para utilizar esse comando.'
    tela.Result.setText(resultado)

log = QtWidgets.QApplication([])
tela= uic.loadUi('main.ui')

tela.Bt_IpConfig.clicked.connect(ipConfig)
tela.Bt_Arp.clicked.connect(arp)
tela.Bt_NetStat.clicked.connect(netstatano)
tela.Bt_Route.clicked.connect(route)
tela.Bt_Ping.clicked.connect(ping)
tela.Bt_Tracert.clicked.connect(tracert)
tela.Bt_Nslookup.clicked.connect(nslookup)

tela.show()
log.exec()