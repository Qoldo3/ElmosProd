from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline
from League.models import League, Team, Prediction, LeagueResult


class TeamInline(TabularInline):
    model = Team
    extra = 1
    fields = ("name", "image")


@admin.register(League)
class LeagueAdmin(ModelAdmin):
    list_display = ("name", "is_active", "first_place_points", "second_place_points", "third_place_points")
    list_filter = ("is_active",)
    search_fields = ("name",)
    inlines = [TeamInline]
    
    fieldsets = (
        ("Basic Information", {
            "fields": ("name", "image", "is_active"),
        }),
        ("Points Configuration", {
            "fields": (
                "first_place_points",
                "second_place_points",
                "third_place_points",
                "fourth_place_points",
                "fifth_place_points",
                "sixth_place_points",
            ),
        }),
    )


@admin.register(Team)
class TeamAdmin(ModelAdmin):
    list_display = ("name", "league", "image")
    list_filter = ("league",)
    search_fields = ("name", "league__name")
    autocomplete_fields = ["league"]


@admin.register(Prediction)
class PredictionAdmin(ModelAdmin):
    list_display = ("profile", "league", "predicted_team", "points", "is_predicted", "created_at")
    list_filter = ("league", "is_predicted", "created_at")
    search_fields = ("profile__user__email", "league__name", "predicted_team__name")
    readonly_fields = ("created_at", "updated_at", "points")
    autocomplete_fields = ["profile", "league", "predicted_team"]
    
    fieldsets = (
        ("Prediction Details", {
            "fields": ("profile", "league", "predicted_team", "is_predicted"),
        }),
        ("Points & Dates", {
            "fields": ("points", "created_at", "updated_at"),
        }),
    )


@admin.register(LeagueResult)
class LeagueResultAdmin(ModelAdmin):
    list_display = (
        "league",
        "first_place",
        "second_place",
        "third_place",
        "fourth_place",
        "fifth_place",
        "sixth_place",
        "updated_at",
    )
    list_filter = ("league", "updated_at")
    search_fields = ("league__name",)
    readonly_fields = ("updated_at",)
    autocomplete_fields = [
        "league",
        "first_place",
        "second_place",
        "third_place",
        "fourth_place",
        "fifth_place",
        "sixth_place",
    ]
    
    fieldsets = (
        ("League", {
            "fields": ("league",),
        }),
        ("Final Positions", {
            "fields": (
                "first_place",
                "second_place",
                "third_place",
                "fourth_place",
                "fifth_place",
                "sixth_place",
            ),
        }),
        ("Metadata", {
            "fields": ("updated_at",),
        }),
    )