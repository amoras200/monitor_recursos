#!/usr/bin/env python3
"""
Monitor de Recursos do Sistema
Verifica CPU, memória, disco e processos e alerta quando ultrapassam limites.
"""

import argparse
import psutil
import time
import sys
from datetime import datetime

def verificar_cpu(limite=80):
    uso = psutil.cpu_percent(interval=1)
    if uso > limite:
        return f"⚠️ CPU: {uso}% (limite: {limite}%)"
    return None

def verificar_memoria(limite=80):
    memoria = psutil.virtual_memory()
    uso = memoria.percent
    if uso > limite:
        return f"⚠️ MEMÓRIA: {uso}% (limite: {limite}%)"
    return None

def verificar_disco(caminho="/", limite=80):
    disco = psutil.disk_usage(caminho)
    uso = disco.percent
    if uso > limite:
        return f"⚠️ DISCO ({caminho}): {uso}% (limite: {limite}%)"
    return None

def verificar_processos(limite=500):
    processos = len(psutil.pids())
    if processos > limite:
        return f"⚠️ PROCESSOS: {processos} (limite: {limite})"
    return None

def enviar_alerta(mensagens):
    if not mensagens:
        return
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n🔔 ALERTAS - {timestamp}")
    for msg in mensagens:
        print(f"   {msg}")

def monitorar(intervalo=60, cpu=80, memoria=80, disco=80, processos=500, loop=True):
    print(f"🖥️ Monitor iniciado - Intervalo: {intervalo}s")
    print(f"Limites: CPU>{cpu}% | MEM>{memoria}% | DISCO>{disco}% | PROCESSOS>{processos}")
    print("Pressione Ctrl+C para parar\n")
    
    try:
        while loop:
            alertas = []
            
            alerta_cpu = verificar_cpu(cpu)
            if alerta_cpu:
                alertas.append(alerta_cpu)
            
            alerta_mem = verificar_memoria(memoria)
            if alerta_mem:
                alertas.append(alerta_mem)
            
            alerta_disco = verificar_disco("/", disco)
            if alerta_disco:
                alertas.append(alerta_disco)
            
            alerta_proc = verificar_processos(processos)
            if alerta_proc:
                alertas.append(alerta_proc)
            
            if alertas:
                enviar_alerta(alertas)
            else:
                print(f"✅ {datetime.now().strftime('%H:%M:%S')} - Todos os recursos OK")
            
            time.sleep(intervalo)
            
    except KeyboardInterrupt:
        print("\n\n🛑 Monitor interrompido pelo usuário")

def monitorar_uma_vez(cpu=80, memoria=80, disco=80, processos=500):
    alertas = []
    
    alerta_cpu = verificar_cpu(cpu)
    if alerta_cpu:
        alertas.append(alerta_cpu)
    
    alerta_mem = verificar_memoria(memoria)
    if alerta_mem:
        alertas.append(alerta_mem)
    
    alerta_disco = verificar_disco("/", disco)
    if alerta_disco:
        alertas.append(alerta_disco)
    
    alerta_proc = verificar_processos(processos)
    if alerta_proc:
        alertas.append(alerta_proc)
    
    if alertas:
        enviar_alerta(alertas)
        return 1
    else:
        print("✅ Todos os recursos dentro dos limites")
        return 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Monitor de recursos do sistema")
    parser.add_argument("--once", action="store_true", help="Executa uma única vez e sai")
    parser.add_argument("-i", "--interval", type=int, default=60, help="Intervalo entre verificações (segundos)")
    parser.add_argument("--cpu", type=int, default=80, help="Limite de CPU em %")
    parser.add_argument("--mem", type=int, default=80, help="Limite de memória em %")
    parser.add_argument("--disk", type=int, default=80, help="Limite de disco em %")
    parser.add_argument("--processos", type=int, default=500, help="Limite de processos")
    
    args = parser.parse_args()
    
    try:
        import psutil
    except ImportError:
        print("❌ Biblioteca 'psutil' não instalada.")
        print("   Instale com: pip3 install psutil")
        sys.exit(1)
    
    if args.once:
        sys.exit(monitorar_uma_vez(args.cpu, args.mem, args.disk, args.processos))
    else:
        monitorar(args.interval, args.cpu, args.mem, args.disk, args.processos)
