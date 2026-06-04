"""add session info to guests

Revision ID: b2f4c1a9d3e7
Revises: 6ad7ecacc121
Create Date: 2026-06-04 10:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


revision = 'b2f4c1a9d3e7'
down_revision = '6ad7ecacc121'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column('guests', sa.Column('ap_mac', sa.String(length=17), nullable=True))
    op.add_column('guests', sa.Column('ip_address', sa.String(length=45), nullable=True))
    op.add_column('guests', sa.Column('user_agent', sa.String(length=255), nullable=True))
    op.add_column('guests', sa.Column('session_minutes', sa.Integer(), nullable=True))


def downgrade():
    op.drop_column('guests', 'session_minutes')
    op.drop_column('guests', 'user_agent')
    op.drop_column('guests', 'ip_address')
    op.drop_column('guests', 'ap_mac')
