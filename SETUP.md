# Setup (macOS, Apple Silicon)

## 1. Install Homebrew

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
eval "$(/opt/homebrew/bin/brew shellenv)"
brew --version
```

## 2. Install the tools

```bash
brew install python@3.12 git gh
python3.12 --version   # expect 3.12.x
```

## 3. Configure Git

```bash
git config --global user.name  "Praveen Kumar Balaji"
git config --global user.email "you@example.com"   # the email on your GitHub account
git config --global init.defaultBranch main
```

## 4. Unzip the project

```bash
mkdir -p ~/Projects && cd ~/Projects
unzip ~/Downloads/automotive-validation-portfolio.zip
cd automotive-validation-portfolio
```

## 5. Python virtual environment

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -c "import can, cantools; print('python-can', can.__version__, '| cantools OK')"
pytest --version
```

Run `source .venv/bin/activate` again each time you open a new Terminal in this folder.

## 6. Create the GitHub repo and push

```bash
gh auth login                     # GitHub.com → HTTPS → log in with a web browser
git init
git add .
git commit -m "Initial portfolio skeleton"
gh repo create automotive-validation-portfolio --public --source=. --push
```

## 7. Editor

PyCharm or VS Code (`brew install --cask visual-studio-code`). Open the project folder and select `.venv` as the Python interpreter.

## Note on CAN

macOS has no SocketCAN, so `vcan0` is not available. All examples use python-can's `virtual` interface, which needs no setup:

```python
import can
bus = can.Bus(interface="virtual", channel="vbus0")
```
