from celery import shared_task
from .models import Loan
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone

@shared_task
def send_loan_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject='Book Loaned Successfully',
            message=f'Hello {loan.member.user.username},\n\nYou have successfully loaned "{book_title}".\nPlease return it by the due date.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass


@shared_task
def check_overdue_loans():
    """
    Checks overdue tasks \n
    Query all loans where is_returned is False and due_date is past. \n
    Send an email reminder to each member with overdue books.
    """
    overdue_loans = Loan.objects.filter(
        return_date__lt=timezone.now().date(), 
        is_returned=False,
    )

    for loan in overdue_loans:
        member_email=loan.member.user.email
        book_title = loan.book.title
        send_mail(
        subject='Your Loan is Overdue',
        message=f'Hello {loan.member.user.username},\n\nYour loan "{book_title}" is overdue.\nPlease return it as soon as possible!',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[member_email],
        fail_silently=False,
    )
    