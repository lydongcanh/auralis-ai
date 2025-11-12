from dotenv import load_dotenv
import asyncio

from src.classification.document_classifier import DocumentClassifier
from src.classification.document_classification_request import DocumentClassificationRequest

load_dotenv()


async def test_classifier():    
    # Initialize the classifier
    classifier = DocumentClassifier()  # Model is loaded from env
    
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
    
    print("Testing Document Classifier...\n")
    
    # Test 1
    print(f"Test 1: {test_request_1.document_name}")
    result_1 = await classifier.classify_async(test_request_1)
    print(f"  Label: {result_1.label.value}")
    print(f"  Description: {result_1.label.description}")
    print()
    
    # Test 2
    print(f"Test 2: {test_request_2.document_name}")
    result_2 = await classifier.classify_async(test_request_2)
    print(f"  Label: {result_2.label.value}")
    print(f"  Description: {result_2.label.description}")
    print()
    
    print("Classification tests completed!")


if __name__ == "__main__":
    asyncio.run(test_classifier())
