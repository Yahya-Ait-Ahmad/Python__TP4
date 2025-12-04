class Paiement:
    def __init__(self,montant: float):
        self._montant = montant
    @property
    def payer(self):
        return f"Paiement de {self._montant} MAD "

class CarteBancaire(Paiement):
    def __init__(self,montant, numero,cvv):
        super().__init__(montant)
        self.numero = numero
        self.cvv = cvv
    @property
    def payer(self):
        return f"{super().payer},Care bancaire : {self.numero}, CVV : {self.cvv}"

class PayPal(Paiement):
    def __init__(self,montant,email,token_api):
        super().__init__(montant)
        self.email = email
        self.token_api = token_api
    @property
    def payer(self):
        return f"{super().payer},PayPal : {self.email}, TOKEN_API : {self.token_api}"

class Crypto(Paiement):
    def __init__(self,montant,identifiant,reseau):
        super().__init__(montant)
        self.identifiant = identifiant
        self.reseau = reseau
    @property
    def payer(self):
        return f"{super().payer},Crypto : {self.identifiant}, RESEAU : {self.reseau}"
def traiter_paiements(liste):
    for c in liste:
        print(c.payer)
    

