def test_index_page(client):
    """Test that the index page loads correctly."""
    response = client.get('/')
    assert response.status_code == 200
    assert b"Dashboard" in response.data

def test_folders_page(client):
    """Test that the folders page loads correctly."""
    response = client.get('/folders')
    assert response.status_code == 200
    assert b"Configure Folders" in response.data

def test_smtp_config_page(client):
    """Test that the SMTP config page loads correctly."""
    response = client.get('/smtp')
    assert response.status_code == 200
    assert b"SMTP Configuration" in response.data

def test_email_templates_page(client):
    """Test that the email templates page loads correctly."""
    response = client.get('/templates')
    assert response.status_code == 200
    assert b"Email Templates" in response.data
