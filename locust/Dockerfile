FROM locustio/locust

RUN pip install faker

# Создаём пользователя без root-прав для безопасности
RUN useradd -m appuser

# Передаём права на папку обычному пользователю
RUN chown -R appuser:appuser /home/appuser

# Переключаемся на непривилегированного пользователя
USER appuser
