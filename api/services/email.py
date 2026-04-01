from config import env

from fastapi_mail import FastMail
from fastapi_mail import MessageType
from fastapi_mail import MessageSchema
from fastapi_mail import ConnectionConfig

config = ConnectionConfig(
  ##################
  TIMEOUT=5,
  MAIL_SSL_TLS=1,
  MAIL_STARTTLS=0,
  VALIDATE_CERTS=0,
  USE_CREDENTIALS=1,
  ##################
  MAIL_PORT=env.mail_port,
  MAIL_FROM=env.mail_username,
  MAIL_SERVER=env.mail_server,
  MAIL_USERNAME=env.mail_username,
  MAIL_PASSWORD=env.mail_password,
)

class EmailService:

  async def auth(email: str, password: str):
    message = \
    MessageSchema(
      body = f"""
        <h4>
          Реквизиты авторизации
        </h4>

        <p>
          <b>Email: </b>
          <span>{email}</span>
        </p>

        <p>
          <b>Password: </b>
          <span>{password}</span>
        </p>
      """,
      ##################
      from_name = (
        "REDIRECTOR"
      ),
      recipients = [
        email
      ],
      subject = (
        "Реквизиты авторизации"
      ),
      subtype = MessageType.html
      ##################
    )

    server = FastMail(
      config
    )
    await server.send_message(
      message
    )