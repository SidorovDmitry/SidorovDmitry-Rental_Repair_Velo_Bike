import uuid
from typing import Optional
from sqlalchemy.orm import Session
from app.core.config import settings
from app.models.payment import Payment, PaymentStatus
from app.schemas.payment import PaymentCreate


# Заглушка для YooKassa (нужно будет установить библиотеку)
# from yookassa import Configuration, Payment as YooPayment


class PaymentService:
    def __init__(self, db: Session):
        self.db = db
        # Configuration.account_id = settings.YOOKASSA_SHOP_ID
        # Configuration.secret_key = settings.YOOKASSA_SECRET_KEY

    def create_payment(self, rental_id: int, amount: float, description: str):
        """Создать платеж через YooKassa"""
        payment_id = str(uuid.uuid4())

        # Заглушка для создания платежа в YooKassa
        # payment = YooPayment.create({
        #     "amount": {
        #         "value": amount,
        #         "currency": "RUB"
        #     },
        #     "confirmation": {
        #         "type": "redirect",
        #         "return_url": "https://yourapp.com/payments/success"
        #     },
        #     "capture": True,
        #     "description": description
        # })

        # Создаем запись о платеже в БД
        payment_in = PaymentCreate(
            rental_id=rental_id,
            amount=amount,
            status=PaymentStatus.PENDING,
            payment_id=payment_id,
            # payment_url=payment.confirmation.confirmation_url
        )

        from app.crud.payment import payment_crud
        payment = payment_crud.create(self.db, obj_in=payment_in)

        return payment

    def handle_webhook(self, data: dict):
        """Обработка вебхука от YooKassa"""
        event = data.get("event")
        object_data = data.get("object", {})

        if event == "payment.succeeded":
            payment_id = object_data.get("id")
            # Обновляем статус платежа в БД
            from app.crud.payment import payment_crud
            payment = payment_crud.get_by_payment_id(self.db, payment_id=payment_id)
            if payment:
                payment_crud.update_status(self.db, db_obj=payment, status=PaymentStatus.SUCCEEDED)

                # Отмечаем аренду как оплаченную
                from app.crud.rental import rental_crud
                rental = rental_crud.get(self.db, id=payment.rental_id)
                if rental:
                    rental.is_paid = True
                    self.db.add(rental)
                    self.db.commit()

        elif event == "payment.canceled":
            payment_id = object_data.get("id")
            from app.crud.payment import payment_crud
            payment = payment_crud.get_by_payment_id(self.db, payment_id=payment_id)
            if payment:
                payment_crud.update_status(self.db, db_obj=payment, status=PaymentStatus.CANCELED)