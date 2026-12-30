from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "body", "is_published", "tags", "attachment"]
        labels = {
            "title": "Document Title",
            "body": "Document Body / Content",
            "is_published": "Publish immediately (mark as Filed / Published)",
            "tags": "Classification Tags",
            "attachment": "Supporting Attachment",
        }
        help_texts = {
            "tags": "Hold Ctrl (or Cmd) to select multiple tags.",
            "attachment": "Optional supporting file (PDF, image, doc, etc.).",
        }
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "doc-input",
                    "placeholder": "Enter document title (e.g., Project Proposal — Q1)",
                }
            ),
            "body": forms.Textarea(
                attrs={
                    "class": "doc-textarea",
                    "rows": 8,
                    "placeholder": "Write or paste the full document content here...",
                }
            ),
            "is_published": forms.CheckboxInput(attrs={"class": "doc-checkbox"}),
            "tags": forms.SelectMultiple(attrs={"class": "doc-select", "size": 4}),
            "attachment": forms.ClearableFileInput(attrs={"class": "doc-file-input"}),
        }
