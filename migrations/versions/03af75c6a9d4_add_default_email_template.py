"""Add default email template

Revision ID: 03af75c6a9d4
Revises: ec3c4f075641
Create Date: 2025-08-15 10:39:44.164937

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '03af75c6a9d4'
down_revision = 'b9624785a97b'
branch_labels = None
depends_on = None


def upgrade():
    email_template_table = sa.table('email_template',
        sa.column('name', sa.String),
        sa.column('subject', sa.String),
        sa.column('body', sa.Text)
    )
    op.bulk_insert(email_template_table,
        [
            {
                'name': 'Daily Summary',
                'subject': 'Daily Log Summary Report',
                'body': """
<h1>Daily Log Summary</h1>
<p>Here is the summary of log activities from the past 24 hours:</p>
<table border="1" style="border-collapse: collapse; width: 100%;">
    <thead>
        <tr>
            <th style="padding: 8px; text-align: left;">Folder Path</th>
            <th style="padding: 8px; text-align: left;">Successes</th>
            <th style="padding: 8px; text-align: left;">Failures</th>
        </tr>
    </thead>
    <tbody>
        {% for summary in summaries %}
        <tr>
            <td style="padding: 8px;">{{ summary.folder.path }}</td>
            <td style="padding: 8px;">{{ summary.success_count }}</td>
            <td style="padding: 8px;">{{ summary.failure_count }}</td>
        </tr>
        {% else %}
        <tr>
            <td colspan="3" style="padding: 8px;">No log activities recorded in the last 24 hours.</td>
        </tr>
        {% endfor %}
    </tbody>
</table>
<p>This is an automated email from the Log Viewer application.</p>
"""
            }
        ]
    )


def downgrade():
    op.execute("DELETE FROM email_template WHERE name = 'Daily Summary'")
