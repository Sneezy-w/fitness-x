#!/usr/bin/env python3
"""
Script to create a PowerPoint presentation for Fitness X project
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_title_slide(prs):
    """Slide 1: Title Slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # Add title
    left = Inches(1)
    top = Inches(2.5)
    width = Inches(8)
    height = Inches(1.5)
    title_box = slide.shapes.add_textbox(left, top, width, height)
    title_frame = title_box.text_frame
    title_frame.text = "FITNESS X"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(54)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(0, 102, 204)
    title_para.alignment = PP_ALIGN.CENTER

    # Add subtitle
    left = Inches(1)
    top = Inches(4.2)
    subtitle_box = slide.shapes.add_textbox(left, top, width, Inches(1))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Fitness Management Platform"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(28)
    subtitle_para.font.color.rgb = RGBColor(100, 100, 100)
    subtitle_para.alignment = PP_ALIGN.CENTER

def create_overview_slide(prs):
    """Slide 2: Project Overview"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])

    title = slide.shapes.title
    title.text = "Project Overview"

    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Fitness X is a comprehensive fitness management platform"

    points = [
        "Full-stack monorepo architecture",
        "Three integrated applications working together",
        "Modern tech stack with TypeScript",
        "Scalable and maintainable codebase",
        "RESTful API with Swagger documentation"
    ]

    for point in points:
        p = tf.add_paragraph()
        p.text = point
        p.level = 1
        p.font.size = Pt(20)

def create_architecture_slide(prs):
    """Slide 3: System Architecture"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])

    title = slide.shapes.title
    title.text = "System Architecture"

    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Three-Tier Monorepo Architecture"

    components = [
        ("Backend API", [
            "NestJS framework",
            "TypeORM with MySQL",
            "JWT authentication",
            "REST API with Swagger docs"
        ]),
        ("Client Portal", [
            "React + Vite",
            "TypeScript",
            "Modern UI for end users"
        ]),
        ("Admin Portal", [
            "UmiJS framework",
            "Comprehensive admin dashboard",
            "Management interface"
        ])
    ]

    for comp_name, features in components:
        p = tf.add_paragraph()
        p.text = comp_name
        p.level = 1
        p.font.size = Pt(20)
        p.font.bold = True

        for feature in features:
            p = tf.add_paragraph()
            p.text = feature
            p.level = 2
            p.font.size = Pt(18)

def create_features_slide(prs):
    """Slide 4: Key Features"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])

    title = slide.shapes.title
    title.text = "Key Features"

    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Member Management"

    features = [
        ("Member Management", "Complete member profile and subscription handling"),
        ("Trainer Management", "Trainer profiles and schedule management"),
        ("Class Booking", "Real-time class scheduling and bookings"),
        ("Membership Types", "Flexible membership plans and pricing"),
        ("Payment Integration", "Secure payment processing with Stripe"),
        ("Statistics Dashboard", "Analytics and reporting capabilities"),
        ("Free Class Allocations", "Promotional and trial class management")
    ]

    for feature_name, description in features:
        p = tf.add_paragraph()
        p.text = f"{feature_name}: {description}"
        p.level = 1
        p.font.size = Pt(18)

def create_tech_stack_slide(prs):
    """Slide 5: Technology Stack"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])

    title = slide.shapes.title
    title.text = "Technology Stack"

    content = slide.placeholders[1]
    tf = content.text_frame

    tech_categories = [
        ("Backend", ["NestJS", "TypeScript", "TypeORM", "MySQL", "JWT"]),
        ("Frontend", ["React", "Vite", "UmiJS", "TypeScript"]),
        ("Infrastructure", ["pnpm workspaces", "Node.js v18+", "Monorepo"]),
        ("Integration", ["Stripe Payment", "Auth0", "RESTful API"])
    ]

    for category, technologies in tech_categories:
        p = tf.add_paragraph()
        p.text = f"{category}: {', '.join(technologies)}"
        p.level = 0
        p.font.size = Pt(20)

def create_database_slide(prs):
    """Slide 6: Database Schema"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])

    title = slide.shapes.title
    title.text = "Database Schema & Entities"

    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Core Data Models"

    entities = [
        "Members - User profiles and accounts",
        "Trainers - Staff and instructor information",
        "Classes - Fitness class definitions",
        "Schedules - Time-based class scheduling",
        "Bookings - Member class reservations",
        "Membership Types - Subscription plans",
        "Membership Subscriptions - Active memberships",
        "Payments - Transaction history",
        "Free Class Allocations - Promotional classes"
    ]

    for entity in entities:
        p = tf.add_paragraph()
        p.text = entity
        p.level = 1
        p.font.size = Pt(18)

def create_deployment_slide(prs):
    """Slide 7: Development & Deployment"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])

    title = slide.shapes.title
    title.text = "Development & Deployment"

    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Quick Start"

    steps = [
        "Install dependencies: pnpm install",
        "Configure environment variables",
        "Setup MySQL database",
        "Run all services: pnpm start",
        "",
        "Access Points:",
        "• Backend API: http://localhost:3000",
        "• Swagger Docs: http://localhost:3000/swagger",
        "• Client Portal: http://localhost:5173",
        "• Admin Portal: http://localhost:8000"
    ]

    for step in steps:
        if step:
            p = tf.add_paragraph()
            p.text = step
            if step.startswith("•"):
                p.level = 1
            else:
                p.level = 0
            p.font.size = Pt(18)

def create_conclusion_slide(prs):
    """Slide 8: Conclusion"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # Add title
    left = Inches(1)
    top = Inches(2)
    width = Inches(8)
    height = Inches(1)
    title_box = slide.shapes.add_textbox(left, top, width, height)
    title_frame = title_box.text_frame
    title_frame.text = "Thank You!"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(48)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(0, 102, 204)
    title_para.alignment = PP_ALIGN.CENTER

    # Add key points
    left = Inches(1.5)
    top = Inches(3.5)
    width = Inches(7)
    height = Inches(2)
    content_box = slide.shapes.add_textbox(left, top, width, height)
    content_frame = content_box.text_frame

    points = [
        "✓ Scalable fitness management solution",
        "✓ Modern full-stack architecture",
        "✓ Comprehensive feature set",
        "✓ Ready for deployment"
    ]

    for i, point in enumerate(points):
        if i == 0:
            content_frame.text = point
            p = content_frame.paragraphs[0]
        else:
            p = content_frame.add_paragraph()
            p.text = point
        p.font.size = Pt(22)
        p.font.color.rgb = RGBColor(60, 60, 60)
        p.alignment = PP_ALIGN.CENTER
        p.space_before = Pt(10)

def main():
    """Main function to create the presentation"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    print("Creating slide 1: Title...")
    create_title_slide(prs)

    print("Creating slide 2: Overview...")
    create_overview_slide(prs)

    print("Creating slide 3: Architecture...")
    create_architecture_slide(prs)

    print("Creating slide 4: Features...")
    create_features_slide(prs)

    print("Creating slide 5: Tech Stack...")
    create_tech_stack_slide(prs)

    print("Creating slide 6: Database...")
    create_database_slide(prs)

    print("Creating slide 7: Deployment...")
    create_deployment_slide(prs)

    print("Creating slide 8: Conclusion...")
    create_conclusion_slide(prs)

    output_file = "Fitness_X_Presentation.pptx"
    prs.save(output_file)
    print(f"\n✓ Presentation created successfully: {output_file}")
    print(f"✓ Total slides: {len(prs.slides)}")

if __name__ == "__main__":
    main()
