# 🤖 Guia de Configuração Jenkins

## 📋 Pré-requisitos

1. **Servidor Jenkins** rodando
2. **Plugins necessários:**
   - Git Plugin
   - Docker Plugin
   - Pipeline Plugin
   - HTML Publisher Plugin
   - Slack Notification (opcional)

---

## 🚀 Setup Rápido

### 1️⃣ Instalar Jenkins (Windows)

#### Opção A: Instalador Windows
```powershell
# Baixar de: https://www.jenkins.io/download/
# Executar instalador
# Acessar: http://localhost:8080
```

#### Opção B: Docker (mais fácil)
```bash
docker run -d -p 8080:8080 -p 50000:50000 \
  -v jenkins_home:/var/jenkins_home \
  --name jenkins \
  jenkins/jenkins:lts
```

### 2️⃣ Configurar Jenkins

1. **Abrir Jenkins:** http://localhost:8080
2. **Pegar senha inicial:**
   ```bash
   # Windows (instalador)
   type "C:\Program Files\Jenkins\secrets\initialAdminPassword"
   
   # Docker
   docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
   ```
3. **Instalar plugins sugeridos**
4. **Criar usuário admin**

### 3️⃣ Instalar Plugins Necessários

**Dashboard → Manage Jenkins → Manage Plugins → Available**

Instalar:
- [x] Git Plugin
- [x] GitHub Plugin
- [x] Docker Pipeline
- [x] HTML Publisher
- [x] JUnit Plugin
- [x] Slack Notification (opcional)

### 4️⃣ Configurar Credenciais GitHub

**Dashboard → Manage Jenkins → Manage Credentials**

1. Clique em **(global)**
2. **Add Credentials**
3. Tipo: **Username with password** ou **SSH key**
4. Username: seu GitHub username
5. Password/Token: Personal Access Token do GitHub
6. ID: `github-credentials`

**Como criar Personal Access Token:**
- GitHub → Settings → Developer settings → Personal access tokens
- Scopes: `repo`, `admin:repo_hook`

### 5️⃣ Criar Job/Pipeline

**Dashboard → New Item**

1. **Nome:** `task-manager-api`
2. **Tipo:** `Pipeline`
3. **OK**

**Configuração do Pipeline:**

#### General
- [x] **GitHub project:** `https://github.com/seu-usuario/task-manager-api`

#### Build Triggers
- [x] **GitHub hook trigger for GITScm polling**
  - Isso faz Jenkins executar quando houver push

#### Pipeline
- **Definition:** `Pipeline script from SCM`
- **SCM:** `Git`
- **Repository URL:** `https://github.com/seu-usuario/task-manager-api.git`
- **Credentials:** Selecione `github-credentials`
- **Branch:** `*/main`
- **Script Path:** `Jenkinsfile`

**Save**

### 6️⃣ Configurar Webhook no GitHub

**GitHub Repository → Settings → Webhooks → Add webhook**

- **Payload URL:** `http://seu-servidor:8080/github-webhook/`
- **Content type:** `application/json`
- **Events:** `Just the push event`
- **Active:** ✅

---

## 📊 Comparação: GitHub Actions vs Jenkins

### GitHub Actions (Atual)
```yaml
# .github/workflows/ci.yml
name: CI Pipeline
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - run: pytest tests/
```

✅ **Fácil configurar**
✅ **Grátis (limites)**
✅ **Integrado ao GitHub**
❌ **Menos controle**
❌ **Depende do GitHub**

### Jenkins
```groovy
// Jenkinsfile
pipeline {
    agent any
    stages {
        stage('Test') {
            steps {
                sh 'pytest tests/'
            }
        }
    }
}
```

✅ **Controle total**
✅ **Auto-hospedado**
✅ **Muito personalizável**
✅ **Múltiplos repositórios**
❌ **Precisa gerenciar servidor**
❌ **Mais complexo**

---

## 🔄 Fluxo Jenkins vs GitHub Actions

### Com GitHub Actions (Atual)
```
Push → GitHub → Actions → Run Tests → Result
```

### Com Jenkins
```
Push → GitHub → Webhook → Jenkins → Run Tests → Result
                           ↓
                    Seu servidor/infra
```

---

## 🎯 Testando o Pipeline

### 1. Fazer Push
```bash
git add .
git commit -m "test: Trigger Jenkins pipeline"
git push origin main
```

### 2. Acompanhar no Jenkins
```
http://localhost:8080/job/task-manager-api/
```

### 3. Ver Console Output
Clique no build number → **Console Output**

---

## 📈 Stages do Pipeline

```
┌─────────────────────────────────────────┐
│ 1. Checkout                             │ ← Clone do repo
├─────────────────────────────────────────┤
│ 2. Setup Environment                    │ ← pip install
├─────────────────────────────────────────┤
│ 3. Code Quality                         │ ← flake8
├─────────────────────────────────────────┤
│ 4. Run Tests                            │ ← pytest
├─────────────────────────────────────────┤
│ 5. Build Docker                         │ ← docker build
├─────────────────────────────────────────┤
│ 6. Test Docker                          │ ← health check
├─────────────────────────────────────────┤
│ 7. Deploy Staging (branch: develop)    │ ← deploy-staging.sh
├─────────────────────────────────────────┤
│ 8. Deploy Production (branch: main)    │ ← deploy-prod.sh
│    [Requer aprovação manual]           │
└─────────────────────────────────────────┘
```

---

## 🔧 Jenkinsfile Explicado

### Estrutura Básica
```groovy
pipeline {
    agent any  // Roda em qualquer agente disponível
    
    environment {
        // Variáveis de ambiente
        PYTHON_VERSION = '3.11'
    }
    
    stages {
        stage('Nome do Stage') {
            steps {
                // Comandos a executar
                sh 'pytest tests/'
            }
        }
    }
    
    post {
        success {
            // O que fazer se passar
        }
        failure {
            // O que fazer se falhar
        }
    }
}
```

### Agent
- `agent any` - Qualquer executor disponível
- `agent { docker { image 'python:3.11' } }` - Container específico
- `agent { label 'linux' }` - Executor específico

### When
```groovy
when {
    branch 'main'  // Só executa na branch main
}
```

---

## 🎨 Personalizações Avançadas

### Notificações Slack
```groovy
post {
    success {
        slackSend(
            color: 'good',
            message: "Build #${env.BUILD_NUMBER} passou! ✅"
        )
    }
}
```

### Notificações Email
```groovy
post {
    failure {
        emailext(
            subject: "Build Falhou: ${env.JOB_NAME}",
            body: "Build #${env.BUILD_NUMBER} falhou.",
            to: 'team@example.com'
        )
    }
}
```

### Aprovação Manual
```groovy
stage('Deploy Production') {
    steps {
        input message: 'Deploy para produção?', ok: 'Deploy!'
        sh './deploy-prod.sh'
    }
}
```

---

## 🐛 Troubleshooting

### Erro: "Docker not found"
**Solução:** Instalar Docker no servidor Jenkins
```bash
# Jenkins precisa ter permissão para usar Docker
sudo usermod -aG docker jenkins
sudo systemctl restart jenkins
```

### Erro: "Python not found"
**Solução:** Instalar Python no servidor
```bash
# Ou usar Docker agent
agent { docker { image 'python:3.11' } }
```

### Webhook não funciona
**Solução:** 
1. Jenkins precisa estar acessível publicamente
2. Usar ngrok para localhost: `ngrok http 8080`
3. Webhook URL: `https://xxxxx.ngrok.io/github-webhook/`

---

## 💰 Custos

### GitHub Actions
- **Grátis:** 2000 minutos/mês (público ilimitado)
- **After:** $0.008/minuto

### Jenkins
- **Servidor:** Custo do servidor/VM
- **Manutenção:** Tempo da equipe
- **Benefício:** Builds ilimitados!

---

## 🎯 Para Apresentação

Você pode dizer:

> "Este projeto está configurado com GitHub Actions, mas também preparei um Jenkinsfile. Em ambientes corporativos, Jenkins é muito usado porque permite controle total e auto-hospedagem. A diferença principal é que Jenkins roda no seu próprio servidor, enquanto GitHub Actions é gerenciado pelo GitHub."

**Comparação:**
- **GitHub Actions:** Fácil, rápido, ideal para projetos pequenos
- **Jenkins:** Controle total, ideal para empresas com infraestrutura própria

---

## ✅ Checklist de Setup

- [ ] Jenkins instalado
- [ ] Plugins instalados
- [ ] Credenciais GitHub configuradas
- [ ] Job/Pipeline criado
- [ ] Jenkinsfile no repositório
- [ ] Webhook configurado
- [ ] Primeiro build executado com sucesso

---

## 📚 Recursos Adicionais

- [Jenkins Documentation](https://www.jenkins.io/doc/)
- [Pipeline Syntax](https://www.jenkins.io/doc/book/pipeline/syntax/)
- [Docker in Jenkins](https://www.jenkins.io/doc/book/pipeline/docker/)
- [Best Practices](https://www.jenkins.io/doc/book/pipeline/pipeline-best-practices/)

---

**Tempo estimado de setup:** 30-60 minutos (primeira vez)
**Dificuldade:** Média (setup), Fácil (uso)
