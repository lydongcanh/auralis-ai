from src.core.document_label import DocumentLabel


class RiskAssessmentGuidelines:    
    @staticmethod
    def get_guidelines(label: DocumentLabel) -> str:        
        guidelines_map = {
            DocumentLabel.FINANCIAL_STATEMENT: """
            Focus on:
            - Material misstatements or accounting irregularities
            - Unusual revenue recognition patterns
            - Debt levels and liquidity concerns (current ratio < 1.5, high debt-to-equity)
            - Going concern issues or negative equity
            - Unexplained variances period-over-period (>20% changes)
            - Missing disclosures or footnotes
            - Related party transactions without proper disclosure
            """,
            
            DocumentLabel.AUDIT_REPORT: """
            Focus on:
            - Qualified opinions or disclaimers
            - Material weaknesses in internal controls
            - Scope limitations
            - Going concern warnings
            - Subsequent events that materially affect financial position
            - Disagreements with management
            - Emphasis of matter paragraphs
            """,
            
            DocumentLabel.TAX_DOCUMENT: """
            Focus on:
            - Aggressive tax positions or structures
            - Unreported income or questionable deductions
            - Transfer pricing issues
            - Offshore arrangements without proper documentation
            - Significant tax liabilities or disputes
            - Inconsistencies with financial statements
            - Pending audits or investigations
            """,
            
            DocumentLabel.LOAN_AGREEMENT: """
            Focus on:
            - Restrictive covenants (financial ratios, operational restrictions)
            - Default provisions and acceleration clauses
            - High interest rates or unfavorable terms
            - Personal guarantees or collateral requirements
            - Change of control provisions
            - Cross-default clauses
            - Prepayment penalties
            - Material adverse change (MAC) clauses
            """,
            
            DocumentLabel.NDA_CONTRACT: """
            Focus on:
            - Overly broad definition of confidential information
            - Unreasonable duration of confidentiality obligations
            - Inadequate exceptions (publicly available, independently developed)
            - Return or destruction obligations not specified
            - Unclear ownership of derivative works
            - Jurisdictional issues
            - Lack of mutual obligations if required
            """,
            
            DocumentLabel.VENDOR_CONTRACT: """
            Focus on:
            - Service level agreements (SLAs) and penalties
            - Termination rights and notice periods
            - Liability caps and indemnification terms
            - Price escalation clauses
            - Exclusivity or lock-in provisions
            - Intellectual property ownership
            - Data security and privacy obligations
            - Renewal terms and auto-renewal clauses
            """,
            
            DocumentLabel.EMPLOYMENT_CONTRACT: """
            Focus on:
            - Non-compete clauses (scope, duration, geography)
            - Non-solicitation provisions
            - Intellectual property assignment (especially pre-existing IP)
            - Termination provisions and severance
            - Compensation structure and unclear bonus criteria
            - At-will employment vs. fixed term
            - Restrictive covenants post-employment
            - Arbitration clauses
            """,
            
            DocumentLabel.LEGAL_LITIGATION: """
            Focus on:
            - Potential financial exposure (damages, settlements)
            - Injunctive relief that could impact operations
            - Class action status or potential
            - Criminal implications
            - Reputational risk
            - Key person involvement
            - Statute of limitations issues
            - Precedent-setting nature of case
            """,
            
            DocumentLabel.SHAREHOLDER_AGREEMENT: """
            Focus on:
            - Drag-along and tag-along rights
            - Liquidation preferences and participation rights
            - Anti-dilution provisions
            - Board composition and voting rights
            - Transfer restrictions and right of first refusal
            - Vesting schedules and acceleration
            - Founder disputes resolution mechanisms
            - Exit strategy alignment
            """,
            
            DocumentLabel.BOARD_MINUTES: """
            Focus on:
            - Conflicts of interest not disclosed
            - Material decisions without proper authorization
            - Inadequate discussion of significant risks
            - Missing required approvals
            - Governance procedure violations
            - Fiduciary duty concerns
            - Lack of independent director oversight
            - Undisclosed related party transactions
            """,
            
            DocumentLabel.ANNUAL_REPORT: """
            Focus on:
            - Risk factors section - new or escalating risks
            - MD&A discrepancies with financial results
            - Legal proceedings and contingencies
            - Related party transactions
            - Executive compensation concerns
            - Market or competitive risks
            - Regulatory compliance issues
            - Forward-looking statements vs. actual results
            """,
            
            DocumentLabel.PATENT_DOCUMENT: """
            Focus on:
            - Prior art that could invalidate claims
            - Overly narrow or broad claim scope
            - Jurisdictional limitations
            - Pending oppositions or challenges
            - Maintenance fee status
            - Assignment or licensing restrictions
            - Expiration dates
            - Freedom to operate concerns
            """,
            
            DocumentLabel.TECHNICAL_DOCUMENT: """
            Focus on:
            - Safety warnings or hazards
            - Regulatory compliance gaps
            - System vulnerabilities or security issues
            - Single points of failure
            - Scalability limitations
            - Deprecated technologies or dependencies
            - Missing specifications or ambiguities
            - Maintenance and support requirements
            """,
            
            DocumentLabel.PRESENTATION: """
            Focus on:
            - Unsupported claims or projections
            - Misleading visualizations
            - Omission of material risks
            - Unrealistic market assumptions
            - Competitive landscape oversimplification
            - Financial projections without basis
            - Compliance with securities regulations (if investor-facing)
            """,
            
            DocumentLabel.MISCELLANEOUS: """
            Focus on:
            - General business risks
            - Compliance and regulatory concerns
            - Contractual obligations
            - Financial implications
            - Operational impacts
            - Legal exposure
            - Missing or ambiguous information
            """
        }
        
        return guidelines_map.get(label, guidelines_map[DocumentLabel.MISCELLANEOUS])
