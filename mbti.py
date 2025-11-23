import random
from collections import defaultdict

class MBTITest:
    def __init__(self):
        self.questions = self._load_questions()
        self.dimension_pairs = [
            ('E', 'I'),  
            ('S', 'N'),   
            ('T', 'F'),  
            ('J', 'P')   
        ]
        
    def _load_questions(self):
        """Load a comprehensive set of MBTI questions"""
        return [
            
            {"question": "You usually find social interactions energizing", "dimension": "E/I", "trait": "E"},
            {"question": "You prefer one-on-one conversations to group activities", "dimension": "E/I", "trait": "I"},
            {"question": "You enjoy being the center of attention", "dimension": "E/I", "trait": "E"},
            {"question": "You need time alone to recharge after social events", "dimension": "E/I", "trait": "I"},
            {"question": "You think out loud and process externally", "dimension": "E/I", "trait": "E"},
            {"question": "You prefer to think through ideas before speaking", "dimension": "E/I", "trait": "I"},
            {"question": "You have a wide circle of friends and acquaintances", "dimension": "E/I", "trait": "E"},
            {"question": "You value deep relationships with a few people", "dimension": "E/I", "trait": "I"},
            {"question": "You feel comfortable starting conversations with strangers", "dimension": "E/I", "trait": "E"},
            {"question": "You wait for others to initiate conversations", "dimension": "E/I", "trait": "I"},
            
            
            {"question": "You focus on reality and how things are", "dimension": "S/N", "trait": "S"},
            {"question": "You focus on possibilities and how things could be", "dimension": "S/N", "trait": "N"},
            {"question": "You prefer concrete, specific information", "dimension": "S/N", "trait": "S"},
            {"question": "You enjoy abstract theories and concepts", "dimension": "S/N", "trait": "N"},
            {"question": "You trust experience and proven methods", "dimension": "S/N", "trait": "S"},
            {"question": "You trust inspiration and new approaches", "dimension": "S/N", "trait": "N"},
            {"question": "You pay attention to details and facts", "dimension": "S/N", "trait": "S"},
            {"question": "You see patterns and connections between ideas", "dimension": "S/N", "trait": "N"},
            {"question": "You prefer step-by-step instructions", "dimension": "S/N", "trait": "S"},
            {"question": "You prefer to learn through insight and discovery", "dimension": "S/N", "trait": "N"},
            
            
            {"question": "You make decisions based on logic and objectivity", "dimension": "T/F", "trait": "T"},
            {"question": "You make decisions based on values and how they affect people", "dimension": "T/F", "trait": "F"},
            {"question": "You value truth and accuracy over tact", "dimension": "T/F", "trait": "T"},
            {"question": "You value harmony and compassion over blunt honesty", "dimension": "T/F", "trait": "F"},
            {"question": "You enjoy debates and intellectual discussions", "dimension": "T/F", "trait": "T"},
            {"question": "You prefer conversations that create connection", "dimension": "T/F", "trait": "F"},
            {"question": "You believe fairness means treating everyone equally", "dimension": "T/F", "trait": "T"},
            {"question": "You believe fairness means considering individual circumstances", "dimension": "T/F", "trait": "F"},
            {"question": "You prioritize justice and principles", "dimension": "T/F", "trait": "T"},
            {"question": "You prioritize mercy and understanding", "dimension": "T/F", "trait": "F"},
            
            
            {"question": "You prefer to have things decided and settled", "dimension": "J/P", "trait": "J"},
            {"question": "You prefer to keep your options open", "dimension": "J/P", "trait": "P"},
            {"question": "You make lists and stick to plans", "dimension": "J/P", "trait": "J"},
            {"question": "You work spontaneously and adapt as you go", "dimension": "J/P", "trait": "P"},
            {"question": "You feel comfortable following schedules", "dimension": "J/P", "trait": "J"},
            {"question": "You feel restricted by schedules and deadlines", "dimension": "J/P", "trait": "P"},
            {"question": "You like to finish projects well before deadlines", "dimension": "J/P", "trait": "J"},
            {"question": "You work best under pressure near deadlines", "dimension": "J/P", "trait": "P"},
            {"question": "You prefer clear rules and structure", "dimension": "J/P", "trait": "J"},
            {"question": "You prefer flexibility and freedom", "dimension": "J/P", "trait": "P"},
        ]
    
    def get_scale_description(self):
        """Return detailed descriptions of each dimension"""
        return {
            "E/I": {
                "E": "Extraversion: Energized by social interaction, think out loud, broad interests",
                "I": "Introversion: Energized by solitude, think before speaking, deep interests"
            },
            "S/N": {
                "S": "Sensing: Focus on facts and details, practical, experience-based",
                "N": "Intuition: Focus on patterns and possibilities, imaginative, theory-based"
            },
            "T/F": {
                "T": "Thinking: Decisions based on logic and objectivity, value truth and fairness",
                "F": "Feeling: Decisions based on values and people, value harmony and compassion"
            },
            "J/P": {
                "J": "Judging: Prefer structure and closure, organized, decisive",
                "P": "Perceiving: Prefer flexibility and options, adaptable, curious"
            }
        }
    
    def get_type_descriptions(self):
        """Return comprehensive type descriptions"""
        return {
            "ISTJ": {
                "name": "The Inspector",
                "description": "Practical, fact-minded, reliable, thorough. Value tradition and order.",
                "strengths": ["Responsible", "Organized", "Loyal", "Practical"],
                "challenges": ["Inflexible", "Resistant to change", "Overly critical"]
            },
            "ISFJ": {
                "name": "The Protector", 
                "description": "Warm, caring, conscientious, dedicated. Protect and serve others.",
                "strengths": ["Supportive", "Reliable", "Observant", "Caring"],
                "challenges": ["Overly humble", "Take things personally", "Resist change"]
            },
            "INFJ": {
                "name": "The Advocate",
                "description": "Insightful, principled, organized, determined. Seek meaning and connection.",
                "strengths": ["Creative", "Insightful", "Determined", "Altruistic"],
                "challenges": ["Perfectionistic", "Sensitive to criticism", "Private"]
            },
            "INTJ": {
                "name": "The Architect",
                "description": "Strategic, logical, independent, driven. Value knowledge and competence.",
                "strengths": ["Strategic", "Independent", "Determined", "Original"],
                "challenges": ["Overly analytical", "Perfectionistic", "Arrogant"]
            },
            "ISTP": {
                "name": "The Crafter",
                "description": "Flexible, analytical, practical, spontaneous. Understand how things work.",
                "strengths": ["Optimistic", "Creative", "Practical", "Spontaneous"],
                "challenges": ["Insensitive", "Easily bored", "Private"]
            },
            "ISFP": {
                "name": "The Artist",
                "description": "Gentle, adaptable, artistic, supportive. Value harmony and authenticity.",
                "strengths": ["Charming", "Sensitive to others", "Artistic", "Loyal"],
                "challenges": ["Overly competitive", "Unpredictable", "Take things personally"]
            },
            "INFP": {
                "name": "The Mediator",
                "description": "Idealistic, curious, adaptable, loyal. Value personal growth and authenticity.",
                "strengths": ["Empathetic", "Creative", "Idealistic", "Flexible"],
                "challenges": ["Unrealistic", "Self-critical", "Impractical"]
            },
            "INTP": {
                "name": "The Thinker",
                "description": "Innovative, analytical, curious, theoretical. Value knowledge and logic.",
                "strengths": ["Analytical", "Original", "Open-minded", "Objective"],
                "challenges": ["Insensitive", "Absent-minded", "Second-guess self"]
            },
            "ESTP": {
                "name": "The Entrepreneur",
                "description": "Energetic, perceptive, practical, spontaneous. Live in the moment.",
                "strengths": ["Bold", "Practical", "Original", "Perceptive"],
                "challenges": ["Impatient", "Risk-taking", "Unstructured"]
            },
            "ESFP": {
                "name": "The Entertainer",
                "description": "Spontaneous, enthusiastic, friendly, practical. Enjoy life and help others enjoy it.",
                "strengths": ["Bold", "Original", "Practical", "Excellent people skills"],
                "challenges": ["Dislike theory", "Easily bored", "Poor long-term planners"]
            },
            "ENFP": {
                "name": "The Campaigner", 
                "description": "Enthusiastic, creative, sociable, free-spirited. See life as full of possibilities.",
                "strengths": ["Curious", "Observant", "Energetic", "Excellent communicators"],
                "challenges": ["Overthink things", "People-pleasing", "Disorganized"]
            },
            "ENTP": {
                "name": "The Debater",
                "description": "Innovative, versatile, outgoing, theoretical. Enjoy intellectual challenges.",
                "strengths": ["Knowledgeable", "Quick-thinking", "Excellent brainstormers", "Charismatic"],
                "challenges": ["Argumentative", "Insensitive", "Dislike routine"]
            },
            "ESTJ": {
                "name": "The Director",
                "description": "Efficient, outgoing, analytical, systematic. Value tradition and order.",
                "strengths": ["Strong-willed", "Practical", "Loyal", "Dedicated"],
                "challenges": ["Inflexible", "Judgmental", "Difficulty relaxing"]
            },
            "ESFJ": {
                "name": "The Caregiver",
                "description": "Caring, social, practical, loyal. Value harmony and cooperation.",
                "strengths": ["Strong practical skills", "Loyal", "Good at creating harmony", "Warm"],
                "challenges": ["Overly sensitive", "Inflexible", "Need approval"]
            },
            "ENFJ": {
                "name": "The Protagonist",
                "description": "Charismatic, inspiring, sociable, organized. Value connection and growth.",
                "strengths": ["Tolerant", "Reliable", "Charismatic", "Natural leaders"],
                "challenges": ["Overly idealistic", "Too selfless", "Fluctuating self-esteem"]
            },
            "ENTJ": {
                "name": "The Commander",
                "description": "Strategic, logical, efficient, outgoing. Value competence and structure.",
                "strengths": ["Efficient", "Energetic", "Self-confident", "Strong-willed"],
                "challenges": ["Stubborn", "Dominating", "Impatient"]
            }
        }

    def run_test(self):
        """Run the complete MBTI test"""
        print("=" * 70)
        print("COMPREHENSIVE MBTI PERSONALITY TEST")
        print("=" * 70)
        print("\nThis test contains 80 questions across 4 personality dimensions.")
        print("For each statement, rate how well it describes you:")
        print("1 - Strongly Disagree")
        print("2 - Disagree") 
        print("3 - Neutral")
        print("4 - Agree")
        print("5 - Strongly Agree")
        print("\nBe honest and choose what feels most natural to you, not what you")
        print("think you 'should' be like.")
        print("\n" + "=" * 70)
        
        
        shuffled_questions = self.questions.copy()
        random.shuffle(shuffled_questions)
        
        scores = defaultdict(int)
        question_count = 0
        
        for q in shuffled_questions:
            question_count += 1
            print(f"\nQuestion {question_count}/80:")
            print(f"Statement: {q['question']}")
            
            while True:
                try:
                    response = int(input("Your rating (1-5): "))
                    if 1 <= response <= 5:
                        break
                    else:
                        print("Please enter a number between 1 and 5")
                except ValueError:
                    print("Please enter a valid number")
            
            
            if response >= 4:  
                scores[q['trait']] += (response - 3)  
            elif response <= 2:  
                
                dimension = q['dimension']
                opposite_trait = None
                for pair in self.dimension_pairs:
                    if dimension == f"{pair[0]}/{pair[1]}":
                        opposite_trait = pair[1] if q['trait'] == pair[0] else pair[0]
                        break
                if opposite_trait:
                    scores[opposite_trait] += (3 - response) 
        
        
        personality_type = ""
        scale_info = self.get_scale_description()
        
        print("\n" + "=" * 70)
        print("YOUR RESULTS")
        print("=" * 70)
        
        for dimension in self.dimension_pairs:
            trait1, trait2 = dimension
            score1 = scores.get(trait1, 0)
            score2 = scores.get(trait2, 0)
            
            if score1 > score2:
                final_trait = trait1
                percentage = int((score1 / (score1 + score2)) * 100) if (score1 + score2) > 0 else 55
            else:
                final_trait = trait2
                percentage = int((score2 / (score1 + score2)) * 100) if (score1 + score2) > 0 else 55
            
            personality_type += final_trait
            
            print(f"\n{dimension[0]}/{dimension[1]}: {final_trait} ({percentage}%)")
            print(f"  {scale_info[f'{dimension[0]}/{dimension[1]}'][final_trait]}")
        
        
        type_info = self.get_type_descriptions().get(personality_type, {})
        
        print(f"\n{'-'*70}")
        print(f"YOUR PERSONALITY TYPE: {personality_type}")
        if type_info:
            print(f"Type Name: {type_info['name']}")
            print(f"\nDescription: {type_info['description']}")
            print(f"\nStrengths: {', '.join(type_info['strengths'])}")
            print(f"Challenges: {', '.join(type_info['challenges'])}")
        
        print(f"\n{'-'*70}")
        print("INTERPRETING YOUR RESULTS:")
        print("This assessment indicates your natural preferences, not abilities.")
        print("All types have unique strengths and valuable contributions to make.")
        print("\nRemember: Personality is complex and this is just one framework.")
        print("Use these insights for self-reflection and personal growth.")
        
        return personality_type

def main():
    test = MBTITest()
    
    while True:
        input("\nPress Enter to start the test...")
        result = test.run_test()
        
        while True:
            retake = input("\nWould you like to take the test again? (y/n): ").lower()
            if retake in ['y', 'n', 'yes', 'no']:
                break
            print("Please enter 'y' or 'n'")
        
        if retake in ['n', 'no']:
            print("\nThank you for taking the MBTI test!")
            break

if __name__ == "__main__":
    main()
