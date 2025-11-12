from enum import Enum

class DocumentLabel(Enum):

    # Financial / Accounting
    FINANCIAL_STATEMENT = ("financial_statement", "Balance sheets, profit & loss, cash flow statements")
    AUDIT_REPORT = ("audit_report", "Auditor's reports highlighting financial compliance and risks")
    TAX_DOCUMENT = ("tax_document", "Tax returns and related schedules")
    LOAN_AGREEMENT = ("loan_agreement", "Debt instruments and loan contracts")

    # Legal / Contractual
    NDA_CONTRACT = ("nda_contract", "Non-disclosure agreements")
    VENDOR_CONTRACT = ("vendor_contract", "Supplier or service agreements")
    EMPLOYMENT_CONTRACT = ("employment_contract", "Employee agreements including obligations and termination clauses")
    LEGAL_LITIGATION = ("legal_litigation", "Court filings, disputes, or ongoing lawsuits")
    SHAREHOLDER_AGREEMENT = ("shareholder_agreement", "Agreements between shareholders defining rights and obligations")

    # Corporate Governance
    BOARD_MINUTES = ("board_minutes", "Minutes from board meetings")
    ANNUAL_REPORT = ("annual_report", "Yearly corporate reports")

    # Intellectual Property / Technical
    PATENT_DOCUMENT = ("patent_document", "Patent filings and related intellectual property documents")
    TECHNICAL_DOCUMENT = ("technical_document", "Product specifications, manuals, and technical docs")

    # Miscellaneous / Others
    PRESENTATION = ("presentation", "Pitch decks, marketing materials, or slides")
    MISCELLANEOUS = ("miscellaneous", "Any document that does not fit the other categories")

    def __init__(self, value, description):
        self._value_ = value
        self.description = description

    def __str__(self):
        return self.value
