import sys

import click


@click.command('me', short_help='Update current user')
@click.option('--name', help='Name of user')
@click.option('--email', help='Email address (login username)')
@click.option('--password', help='New password')
@click.option('--current-password', help='Current password, needed to change password or email')
@click.option('--text', help='Description of user')
@click.pass_obj
def cli(obj, name, email, password, current_password, text):
    """Update current user details, including password reset."""
    if not any([name, email, password, text]):
        click.echo('Nothing to update.')
        sys.exit(1)

    client = obj['client']
    try:
        user = client.update_me(name=name, email=email, password=password, current_password=current_password, text=text)
    except Exception as e:
        click.echo(f'ERROR: {e}', err=True)
        sys.exit(1)
    click.echo(user.id)
