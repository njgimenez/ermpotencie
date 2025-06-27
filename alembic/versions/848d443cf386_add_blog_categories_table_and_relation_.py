"""add blog_categories table and relation to blog_posts

Revision ID: 848d443cf386
Revises: 
Create Date: 2025-06-27 10:27:56.149266

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = '848d443cf386'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.create_table(
        'blog_categories',
        sa.Column('id', sa.Integer(), primary_key=True, nullable=False),
        sa.Column('nombre', sa.String(), unique=True, index=True, nullable=False)
    )
    op.add_column('blog_posts', sa.Column('blog_category_id', sa.Integer(), nullable=True))
    op.create_foreign_key('fk_blog_category', 'blog_posts', 'blog_categories', ['blog_category_id'], ['id'])
    op.create_index('ix_blog_categories_nombre', 'blog_categories', ['nombre'], unique=True)
    op.create_index('ix_blog_categories_id', 'blog_categories', ['id'], unique=False)

def downgrade() -> None:
    op.drop_constraint('fk_blog_category', 'blog_posts', type_='foreignkey')
    op.drop_column('blog_posts', 'blog_category_id')
    op.drop_index('ix_blog_categories_nombre', table_name='blog_categories')
    op.drop_index('ix_blog_categories_id', table_name='blog_categories')
    op.drop_table('blog_categories')
