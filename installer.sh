#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${1:-}"
BOT_USER="${2:-telegram}"
INSTALL_DIR="/home/${BOT_USER}/bot"
VENV_DIR="${INSTALL_DIR}/venv"
SERVICE_NAME="chatbot.service"
SERVICE_PATH="/etc/systemd/system/${SERVICE_NAME}"

if [[ -z "$REPO_URL" ]]; then
  echo "Usage: sudo $0 <git-repo-url> [user-name]"
  exit 2
fi

echo "Установка чатбота из $REPO_URL под пользователем $BOT_USER..."

# 1) Создать пользователя, если нужно
if id -u "$BOT_USER" >/dev/null 2>&1; then
  echo "Пользователь $BOT_USER уже существует"
else
  echo "Создаю пользователя $BOT_USER..."
  useradd -m -s /bin/bash "$BOT_USER"
fi

# 2) Клонируем репо
if [[ -d "$INSTALL_DIR" ]]; then
  echo "Каталог $INSTALL_DIR уже существует, обновляю репо..."
  sudo -u "$BOT_USER" git -C "$INSTALL_DIR" pull || true
else
  echo "Клонирую в $INSTALL_DIR..."
  sudo -u "$BOT_USER" git clone "$REPO_URL" "$INSTALL_DIR"
fi

# 3) Создаём виртуальное окружение и ставим зависимости
echo "Создаю venv в $VENV_DIR..."
python3 -m venv "$VENV_DIR"
# Устанавливаем pip в venv
"$VENV_DIR/bin/python" -m pip install --upgrade pip
if [[ -f "${INSTALL_DIR}/requirements.txt" ]]; then
  echo "Устанавливаю зависимости..."
  "$VENV_DIR/bin/pip" install -r "${INSTALL_DIR}/requirements.txt"
else
  echo "requirements.txt не найден — пропускаю pip install"
fi

# 4) Создаём папку для runtime, логов
mkdir -p "${INSTALL_DIR}/data" "${INSTALL_DIR}/logs"
chown -R "$BOT_USER:$BOT_USER" "${INSTALL_DIR}"

# 5) Создаём systemd unit
echo "Создаю systemd unit..."
cat > /tmp/${SERVICE_NAME} <<EOF
[Unit]
Description=Telegram Chatbot Service
After=network.target

[Service]
Type=simple
User=${BOT_USER}
WorkingDirectory=${INSTALL_DIR}
EnvironmentFile=${INSTALL_DIR}/.env
ExecStart=${VENV_DIR}/bin/python -m bot.main
Restart=always
RestartSec=5
StandardOutput=append:${INSTALL_DIR}/logs/stdout.log
StandardError=append:${INSTALL_DIR}/logs/stderr.log

[Install]
WantedBy=multi-user.target
EOF

mv /tmp/${SERVICE_NAME} "${SERVICE_PATH}"
chmod 644 "${SERVICE_PATH}"
systemctl daemon-reload
systemctl enable --now "${SERVICE_NAME}"

echo "Установка завершена. Сервис: ${SERVICE_NAME}"
echo "Положите файл .env в ${INSTALL_DIR} (или скопируйте .env.example) и перезапустите systemd, если нужно:"
echo "  sudo cp ${INSTALL_DIR}/.env.example ${INSTALL_DIR}/.env"
echo "  sudo systemctl restart ${SERVICE_NAME}"
