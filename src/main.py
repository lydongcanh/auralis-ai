from dotenv import load_dotenv
import asyncio

from src.classification.document_classifier import DocumentClassifier
from src.classification.document_classification_request import DocumentClassificationRequest
from src.risk_identification.risk_identifier import RiskIdentifier
from src.risk_identification.risk_identification_request import RiskIdentificationRequest
from src.core.document_label import DocumentLabel

load_dotenv()


async def test_classification():
    """Test document classification."""
    print("=" * 80)
    print("TESTING DOCUMENT CLASSIFICATION")
    print("=" * 80)
    
    classifier = DocumentClassifier()
    
    # Test case 1: Financial statement
    test_request_1 = DocumentClassificationRequest(
        document_name="Q4_2024_financial_report.pdf",
        document_text="""
            QUARTERLY FINANCIAL STATEMENT
            Q4 2024
            
            Revenue: $5,234,000
            Operating Expenses: $3,456,000
            Net Income: $1,778,000
            
            Assets: $25,000,000
            Liabilities: $12,000,000
            Equity: $13,000,000
        """,
        document_extension="pdf",
        project_type="due_diligence"
    )
    
    # Test case 2: NDA
    test_request_2 = DocumentClassificationRequest(
        document_name="vendor_nda.docx",
        document_text="""
            NON-DISCLOSURE AGREEMENT
            
            This Non-Disclosure Agreement is entered into by and between Company A and Company B
            for the purpose of preventing the unauthorized disclosure of Confidential Information.
            The parties agree to maintain confidentiality of all proprietary information shared.
        """,
        document_extension="docx",
        project_type="legal_review"
    )
    
    print(f"\nTest 1: {test_request_1.document_name}")
    result_1 = await classifier.classify_async(test_request_1)
    print(f"  Label: {result_1.label.value}")
    print(f"  Description: {result_1.label.description}")
    
    print(f"\nTest 2: {test_request_2.document_name}")
    result_2 = await classifier.classify_async(test_request_2)
    print(f"  Label: {result_2.label.value}")
    print(f"  Description: {result_2.label.description}")
    
    print("\n✓ Classification tests completed!\n")
    
    return result_1, result_2


async def test_risk_identification():
    """Test risk identification on different document types."""
    print("=" * 80)
    print("TESTING RISK IDENTIFICATION")
    print("=" * 80)
    
    risk_identifier = RiskIdentifier()
    
    # Test 1: Financial statement with concerning metrics
    financial_request = RiskIdentificationRequest(
        document_name="Q3_2024_Financial_Statement.pdf",
        document_text="""
            ABC CORPORATION
            FINANCIAL STATEMENT - Q3 2024
            
            INCOME STATEMENT:
            Revenue: $2,150,000 (down 35% from Q2)
            Cost of Goods Sold: $1,800,000
            Gross Profit: $350,000
            Operating Expenses: $580,000
            Operating Loss: ($230,000)
            Interest Expense: $180,000
            Net Loss: ($410,000)
            
            BALANCE SHEET:
            Current Assets: $1,200,000
            Total Assets: $8,500,000
            Current Liabilities: $3,400,000
            Long-term Debt: $6,200,000
            Total Liabilities: $9,600,000
            Shareholders' Equity: ($1,100,000) - NEGATIVE
            
            CASH FLOW:
            Operating Cash Flow: ($320,000)
            Cash and Equivalents: $180,000 (down from $850,000 last quarter)
            
            NOTES:
            - Company has defaulted on one debt covenant
            - Several customers representing 40% of revenue have indicated they may switch vendors
            - Ongoing lawsuit with former partner claiming $2.5M in damages
            - Auditor raised going concern issues
        """,
        document_label=DocumentLabel.FINANCIAL_STATEMENT,
        project_type="acquisition_due_diligence"
    )
    
    print(f"\nAnalyzing: {financial_request.document_name}")
    print(f"Document Type: {financial_request.document_label.value}")
    print("\nIdentifying risks...")
    
    result = await risk_identifier.identify_risks_async(financial_request)
    
    print("=" * 80)
    print("RISK ANALYSIS RESULTS")
    print("=" * 80)
    print(f"\nTotal Risks Identified: {result.total_risk_count}")
    print(f"Critical Risks: {len(result.critical_risks)}")
    print(f"High Risks: {len(result.high_risks)}")
    
    print(f"\n{'─' * 80}")
    print("DETAILED RISKS:")
    print(f"{'─' * 80}")
    
    for i, risk in enumerate(result.risks, 1):
        print(f"\n[{i}] {risk.severity.upper()} - {risk.category}")
        print(f"    Title: {risk.title}")
        print(f"    Description: {risk.description}")
        if risk.location:
            print(f"    Location: {risk.location}")
        if risk.recommendation:
            print(f"    Recommendation: {risk.recommendation}")
    
    print("\n✓ Risk identification test completed!\n")


async def main():
    """Run all tests."""
    try:
        # Test classification
        await test_classification()
        
        # Test risk identification
        await test_risk_identification()
        
        print("=" * 80)
        print("ALL TESTS COMPLETED SUCCESSFULLY")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
