from enum import Enum

class Person:
    CAR = "CAR"
    DEB = "DEB"

class CardType:
    VISA = "VISA"
    MASTERCARD = "MASTERCARD"
    AMEX = "AMEX"
    DEBIT = "DEBITO"

class PaymentMethod(Enum):
    CASH = "EFECTIVO"
    TRANSFER = "TRANSFERENCIA"
    
    @staticmethod
    def credit_card(card_type, person):
        return f"{card_type} {person}"

    @staticmethod
    def get_all_payment_methods():
        desired_order = [
            PaymentMethod.MASTERCARD_CAR.value, # "MASTERCARD CAR"
            PaymentMethod.VISA_CAR.value,       # "VISA CAR"
            PaymentMethod.VISA_DEB.value,       # "VISA DEB"
            PaymentMethod.DEBIT.value,          # "DEBITO"
            PaymentMethod.CASH.value,     # "EFECTIVO"
            PaymentMethod.TRANSFER.value, # "TRANSFERENCIA"
            PaymentMethod.AMEX_DEB.value,       # "AMEX DEB"
        ]
        return desired_order

    # Tarjetas predefinidas para facilitar el uso
    VISA_CAR = credit_card(CardType.VISA, Person.CAR)
    VISA_DEB = credit_card(CardType.VISA, Person.DEB)
    MASTERCARD_CAR = credit_card(CardType.MASTERCARD, Person.CAR)
    AMEX_DEB = credit_card(CardType.AMEX, Person.DEB)
    DEBIT = CardType.DEBIT

class ColumnsOrder:
    DATE = 0
    DESCRIPTION = 1
    AMOUNT = 2
    PAYMENT_METHOD = 3

class Message:
    LAST_EXPENSES = "Últimos gastos"
    MAIN_MENU = "Menú principal"
    BACK = "🔙 Volver"
    EXPENSE_VIEW = "Últimos gastos"
    EXPENSE_VIEW_EMPTY = "No hay gastos registrados 🔍"
    FORMAT_ERROR = "Formato incorrecto"
    EXPENSE_VIEW_HEADER = "Método - Cantidad - Descripción"

    REGISTER_EXPENSE = "Registrar gasto"
    PAYMENT_METHOD = "Elige el método de pago"
    AMOUNT = "Ingresa el monto del gasto"
    DESCRIPTION = "Ingresa la descripción del gasto"
    REGISTER_DONE = "Gasto registrado correctamente"
    REGISTER_ERROR = "Hubo un error al guardar el gasto. Inténtalo de nuevo o contacta al administrador."
    NOT_AUTHORIZED = "No tienes permisos para usar este bot"

    HELP = "Presiona /start para iniciar el bot"


class Emoji:
    CASH = "💵"
    TRANSFER = "💰"
    CREDIT_CARD = "💳"
    DEBIT_CARD = "💳"


if __name__ == "__main__":  
    print(PaymentMethod.VISA_CAR.value)
    print(PaymentMethod.VISA_DEB.value)
    print(PaymentMethod.MASTERCARD_CAR.value)
    print(PaymentMethod.AMEX_DEB.value)
    print(PaymentMethod.DEBIT.value)
    print(Emoji.CASH)
    print(Emoji.TRANSFER)
    print(Emoji.CREDIT_CARD)
    print(Emoji.DEBIT_CARD)
    print(PaymentMethod.get_all_payment_methods())

