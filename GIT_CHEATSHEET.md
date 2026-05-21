# Git Cheat Sheet

## Configuración inicial (solo una vez)
```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu@email.com"
```

---

## Crear / Clonar repo
```bash
git init                        # inicializar repo en carpeta actual
git clone <url>                 # clonar repo existente
git clone <url> mi-carpeta      # clonar en carpeta con nombre específico
```

---

## Estado y cambios
```bash
git status                      # ver archivos modificados / sin trackear
git diff                        # ver cambios no guardados en staging
git diff --staged               # ver cambios ya en staging
```

---

## Guardar cambios (commit)
```bash
git add archivo.py              # agregar un archivo al staging
git add .                       # agregar todos los cambios
git add *.py                    # agregar todos los .py

git commit -m "mensaje"         # guardar con mensaje
git commit -am "mensaje"        # add + commit en un solo paso (solo archivos ya trackeados)
```

---

## Historial
```bash
git log                         # historial completo
git log --oneline               # historial resumido (una línea por commit)
git log --oneline --graph       # historial con ramas visual
git log -5                      # últimos 5 commits
```

---

## Ramas (branches)
```bash
git branch                      # listar ramas locales
git branch mi-rama              # crear rama
git switch mi-rama              # cambiar a una rama
git switch -c mi-rama           # crear y cambiar en un paso

git merge mi-rama               # fusionar rama hacia la rama actual
git branch -d mi-rama           # eliminar rama (solo si ya fue mergeada)
git branch -D mi-rama           # eliminar rama forzado
```

---

## Remoto (GitHub)
```bash
git remote add origin <url>     # conectar repo local con GitHub
git remote -v                   # ver remotos configurados

git push origin main            # subir cambios a main
git push -u origin main         # subir y configurar como default (primera vez)
git push                        # subir (después de configurar con -u)

git pull                        # bajar y fusionar cambios del remoto
git fetch                       # bajar cambios sin fusionar
```

---

## Deshacer cosas
```bash
git restore archivo.py          # descartar cambios no guardados de un archivo
git restore .                   # descartar TODOS los cambios no guardados

git reset HEAD~1                # deshacer el último commit (cambios quedan en archivos)
git reset --hard HEAD~1         # deshacer el último commit y BORRAR los cambios ⚠️

git revert <hash>               # crear un nuevo commit que deshace uno anterior (más seguro)
```

---

## Stash (guardar cambios temporalmente)
```bash
git stash                       # guardar cambios sin hacer commit
git stash pop                   # recuperar los cambios guardados
git stash list                  # ver todos los stashes guardados
git stash drop                  # eliminar el stash más reciente
```

---

## Tags (versiones)
```bash
git tag v1.0                    # crear tag en el commit actual
git tag                         # listar tags
git push origin v1.0            # subir tag a GitHub
```

---

## Comandos útiles varios
```bash
git shortlog -sn                # ver cuántos commits tiene cada persona
git blame archivo.py            # ver quién escribió cada línea
git show <hash>                 # ver detalle de un commit específico
git cherry-pick <hash>          # copiar un commit específico a la rama actual
```

---

## Flujo típico de trabajo
```bash
git status                      # 1. revisar qué cambié
git add .                       # 2. preparar cambios
git commit -m "descripción"     # 3. guardar con mensaje claro
git push                        # 4. subir a GitHub
```
