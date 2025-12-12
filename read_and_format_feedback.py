
import pandas as pd

def read_and_format_feedback(app_review_df, email_reviews_df):    
    # Format emails
    emails_formatted = email_reviews_df.assign(
        source='email',
        id=email_reviews_df['email_id'],
        text=email_reviews_df['feedback'] if 'feedback' in email_reviews_df.columns else email_reviews_df['body']
    )[['id', 'source', 'text']]
    
    # Format app reviews
    app_reviews_formatted = app_review_df.assign(
        source='app_store',
        id=app_review_df['review_id'],
        # Assuming your app reviews CSV has 'id' and 'text' columns
        # Adjust column names as needed
        text=app_review_df['review'] if 'review' in app_review_df.columns else app_review_df['review_text']
    )[['id', 'source', 'text']]
    
    # Combine and convert to records
    combined_df = pd.concat([emails_formatted, app_reviews_formatted], ignore_index=True)
    formatted_feedback = combined_df.to_dict('records')
    
    return formatted_feedback