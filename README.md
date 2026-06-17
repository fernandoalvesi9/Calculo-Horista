# Calculo Horista

Sistema de pagamento para trabalhador horista desenvolvido em Python com interface colorida no terminal.

## Descricao

Projeto desenvolvido por Fernando Alves.
O sistema calcula o salario de trabalhadores horistas, incluindo horas extras, adicionais e descontos, gerando um recibo completo no console.

## Funcionalidades

- Cadastro do trabalhador: nome, CPF e cargo
- Validacao de CPF (11 digitos numericos)
- Calculo de horas normais e horas extras
- Percentual de adicional sobre horas extras configuravel
- Desconto geral percentual
- Recibo formatado com cores no terminal
- Validacao de todas as entradas

## Calculos Realizados

| Campo                  | Formula                              |
|------------------------|--------------------------------------|
| Salario Normal         | Horas Normais x Valor da Hora        |
| Adicional Extra        | Horas Extras x Valor Hora x (% / 100)|
| Total Horas Extras     | Horas Extras x Valor Hora + Adicional|
| Salario Bruto          | Salario Normal + Total Horas Extras  |
| Desconto               | Salario Bruto x (Desconto % / 100)   |
| Salario Liquido        | Salario Bruto - Desconto             |

## Como Executar

Pre-requisito: Python 3.6 ou superior

```bash
python calculo_horista.py
```

## Autor

Fernando Alves - Projeto Calculo Horista (29/05/2026)
