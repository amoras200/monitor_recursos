# Monitor de Recursos do Sistema

## Objetivo
Script em Python que monitora CPU, memória, disco e processos, disparando alertas quando os limites são ultrapassados.

## Tecnologias
- Python 3
- psutil
- argparse

## Como usar
```bash
## Verificação única
python3 monitor_recursos.py --once

## Monitoramento contínuo (a cada 30s)
python3 monitor_recursos.py -i 30

## Com limites personalizados
python3 monitor_recursos.py --once --cpu 50 --mem 70 --disk 85
```

## Exemplo de saída
```bash
✅ 14:23:15 - Todos os recursos OK

🔔 ALERTAS - 2026-03-22 14:25:15
   ⚠️ CPU: 94% (limite: 80%)
   ⚠️ MEMÓRIA: 87% (limite: 80%)
```

<img src="printterminal.png" alt="Description" width="600"/>
