from paiements import Paiement,CarteBancaire,PayPal,Crypto,traiter_paiements

if __name__ == "__main__":
    liste = [
        Paiement(100),
        Paiement(200),
        CarteBancaire(150, "4539682995824381", "123"),
        CarteBancaire(99, "4485275742308327", "777"),
        PayPal(75, "user@example.com", "TOKEN9988"),
        PayPal(10, "test@paypal.com", "XYZ123"),
        Crypto(300, "0xFF98AA22", "ETH"),
        Crypto(125, "1BvBMSEYstWetqTF", "BTC")
    ]
    traiter_paiements(liste)
