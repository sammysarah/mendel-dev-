import stripe

# Hier den kopierten Schlüssel einfügen:
stripe.api_key = "sk_live_HIER_KEY_EINFUEGEN"

try:
    token = stripe.Token.create(
        bank_account={
            'country': 'DE',
            'currency': 'eur',
            'account_holder_name': 'Andre Schönfeld',
            'account_holder_type': 'individual',
            'account_number': 'DE48100101780386090644',
        }
    )
    acc = stripe.Account.retrieve()
    bank = acc.external_accounts.create(external_account=token.id)
    print(f"Erfolgreich verknüpft: {bank.bank_name} (IBAN Endung: ...{bank.last4})")
except Exception as e:
    print("Fehler beim Hinterlegen:", e)
