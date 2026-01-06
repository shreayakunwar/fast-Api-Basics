"""initial

Revision ID: 0001_initial
Revises: 
Create Date: 2026-01-06 00:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '0001_initial'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'questions',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('question_text', sa.String(length=255), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=True),
    )

    op.create_table(
        'choices',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('choice_text', sa.String(length=255), nullable=True),
        sa.Column('is_correct', sa.Boolean(), nullable=True),
        sa.Column('question_id', sa.Integer(), sa.ForeignKey('questions.id'), nullable=True),
    )


def downgrade():
    op.drop_table('choices')
    op.drop_table('questions')
