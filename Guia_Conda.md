# Guia para Instalar o Conda e Criar Ambientes Virtuais

## Instalação do Conda

O Conda é um gerenciador de pacotes e ambientes para Python. Para instalar o Conda no Windows, siga estes passos:

1. Baixe o instalador do Miniconda (uma versão minimalista do Conda) do site oficial: [https://docs.conda.io/en/latest/miniconda.html](https://docs.conda.io/en/latest/miniconda.html).
2. Escolha a versão para Windows (arquivo .exe).
3. Execute o instalador e siga as instruções na tela. Recomenda-se instalar para todos os usuários e adicionar o Conda ao PATH.
4. Após a instalação, reinicie o terminal ou abra um novo prompt de comando/PowerShell.
5. Verifique a instalação executando: `conda --version`.

## Espaço Consumido

- O instalador do Miniconda tem cerca de 50-100 MB.
- O ambiente base do Conda (instalado por padrão) consome aproximadamente 300-500 MB de espaço em disco, dependendo das dependências.
- Ambientes virtuais adicionais consomem espaço extra baseado nos pacotes instalados (geralmente 100-500 MB por ambiente simples, mas pode variar).

## Criando um Ambiente Virtual com o Conda

Para criar um ambiente virtual isolado:

1. Abra o terminal (Prompt de Comando ou PowerShell).
2. Execute o comando para criar um novo ambiente: `conda create -n meu_ambiente python=3.9` (substitua "meu_ambiente" pelo nome desejado e a versão do Python se necessário).
3. Confirme a instalação pressionando 'y' quando solicitado.
4. Ative o ambiente: `conda activate meu_ambiente`.
   - **Nota para PowerShell no Windows**: Certifique-se de que o Conda está inicializado executando `conda init powershell` uma vez (apenas na primeira vez). Feche e reabra o PowerShell. O prompt mostrará o nome do ambiente ativo entre parênteses, como `(meu_ambiente) PS C:\>`. Se não aparecer, o ambiente não foi ativado corretamente.
5. Para desativar: `conda deactivate`.
   - **Nota para PowerShell**: Após desativar, o prompt voltará ao normal, sem o nome do ambiente entre parênteses.
6. Para listar ambientes: `conda env list`.
7. Para remover um ambiente: `conda env remove -n meu_ambiente`.

Lembre-se de ativar o ambiente sempre que quiser usá-lo para instalar pacotes ou executar scripts.