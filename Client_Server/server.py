import socket

HOST = "127.0.0.1"
PORT = 65432

'''
1. chiedere il nickname
2. gestire il messaggio in entrata
 2a. gestire "exit" per uscire
 2b. gestire "/list" per la lista di utenti connessi
 2c. gestire "/help" per mostrare l'elenco dei comandi
 2d. gestire "/w" il messaggio in privato
3. mandare il messaggio in broadcast
'''

if __name__ == "__main__":
    
    with socket.socket(socket.AF_INET, socket.sock_STEAM) as s:
        s.bind ( (HOST, PORT) )
        s.listen()
        
        print(f"[SERVER AVVIATO] in ascolto su {HOST}:{PORT}")
        
        while True:
            conn, addr = s.accept() #destrutturazione della tupla di accept
            
            try:
                while True:
                    data = conn.recv(1024)
                    
                    if not data:
                        break
                    
                    messaggio = data.decode().strip()
                    
                    if messaggio.lower() == "exit":
                        break
                    
                    if messaggio.lower() == "/list":
                        # deve rispondere solo a chi l'ha chiesto mandando la lista degli utenti connessi
                        # 1. recupero chi ha chiesto /list
                        # 2. creo la lista di utenti
                        # 3. rispondo con la lista di utenti
                        continue
                    
                    if messaggio.lower() == "/help":
                        # rispondo con la lista dei commandi
                        continue
                    
                    if messaggio.startswith("/w "):
                        #ricevo il messaggio --> /w <destinatario> <messaggio>
                        # splitting del messaggio --> ["/w", "<destinatario>", "<messaggio>""]
                        # se la lista h ameno di 3 elementi --> ERRORE
                        continue
                    
                    else:
                        # mando in broadcast il messaggio ricevuto
                        continue
                    
            except:
                pass 
            
            finally:
                # pulizia del thread
                # chiusura della connessione
                conn.close()
                # dico ad altri <utente> si e' scollegato