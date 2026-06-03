def generate_questions(role, difficulty):

    questions = {
        "AI Engineer": {
            "Easy": {
                "technical": [
                    "What is Machine Learning?",
                    "What is the difference between AI and ML?",
                    "What is supervised learning?",
                    "What is a neural network?",
                    "What is overfitting?"
                ],
                "hr": [
                    "Tell me about yourself.",
                    "Why do you want to be an AI Engineer?",
                    "What are your strengths and weaknesses?",
                    "Where do you see yourself in 5 years?",
                    "Why should we hire you?"
                ],
                "aptitude": [
                    "If a train travels at 60km/h for 2 hours, how far does it travel?",
                    "What is 15% of 200?",
                    "Find the next number: 2, 4, 8, 16, __",
                    "If 5 workers complete a job in 10 days, how many days for 10 workers?",
                    "A shopkeeper sells an item for Rs.120 at 20% profit. What is the cost price?"
                ]
            },
            "Medium": {
                "technical": [
                    "Explain the difference between CNN and RNN.",
                    "What is gradient descent?",
                    "Explain bias-variance tradeoff.",
                    "What is backpropagation?",
                    "What is the difference between precision and recall?",
                    "Explain transfer learning.",
                    "What is regularization in ML?"
                ],
                "hr": [
                    "Describe a challenging project you worked on.",
                    "How do you handle pressure and deadlines?",
                    "Tell me about a time you worked in a team.",
                    "What motivates you to learn new technologies?",
                    "How do you stay updated with AI trends?"
                ],
                "aptitude": [
                    "Two pipes fill a tank in 6 and 8 hours. How long together?",
                    "Find missing: 1, 4, 9, 16, 25, __",
                    "Speed of boat is 10km/h, stream 2km/h. Time to go 24km upstream?",
                    "If log(2)=0.301, find log(8).",
                    "A car depreciates 10% yearly. Value after 2 years if Rs.100000?"
                ]
            },
            "Hard": {
                "technical": [
                    "Explain attention mechanism in transformers.",
                    "What is BERT and how does it work?",
                    "Explain GANs and their applications.",
                    "What is the vanishing gradient problem?",
                    "Explain LSTM and how it solves RNN problems.",
                    "What is reinforcement learning? Explain Q-learning.",
                    "Difference between batch normalization and layer normalization."
                ],
                "hr": [
                    "Describe a situation where you failed and what you learned.",
                    "How would you explain a complex AI model to a non-technical person?",
                    "Tell me about a time you disagreed with your team.",
                    "How do you prioritize tasks when working on multiple projects?",
                    "Describe your biggest achievement in AI/ML."
                ],
                "aptitude": [
                    "Probability of drawing 2 aces from a deck of 52 cards?",
                    "Train 200m long passes a pole in 10 seconds. Speed in km/h?",
                    "Solve: 2x + 3y = 12 and x - y = 1, find x and y.",
                    "A sphere of radius 3cm melted into cylinder of radius 3cm. Find height.",
                    "A and B together earn Rs.1500 in 12 days. A alone in 20 days. B daily earning?"
                ]
            }
        },
        "Data Analyst": {
            "Easy": {
                "technical": [
                    "What is Data Analysis?",
                    "What is the difference between mean, median and mode?",
                    "What is SQL?",
                    "What is Excel VLOOKUP?",
                    "What is a pivot table?"
                ],
                "hr": [
                    "Tell me about yourself.",
                    "Why do you want to be a Data Analyst?",
                    "What are your strengths?",
                    "Where do you see yourself in 5 years?",
                    "Why should we hire you?"
                ],
                "aptitude": [
                    "What is 25% of 400?",
                    "Find average of 10, 20, 30, 40, 50.",
                    "If sales increased from 200 to 250, what is % increase?",
                    "Find next: 5, 10, 20, 40, __",
                    "A product costs Rs.500. After 10% discount, what is price?"
                ]
            },
            "Medium": {
                "technical": [
                    "What is the difference between INNER JOIN and LEFT JOIN?",
                    "Explain GROUP BY in SQL.",
                    "What is data normalization?",
                    "What is a histogram?",
                    "Explain the concept of outliers.",
                    "What is Tableau and how is it used?",
                    "What is the difference between OLAP and OLTP?"
                ],
                "hr": [
                    "Tell me about a data project you worked on.",
                    "How do you handle missing data?",
                    "Describe a time you found an important insight from data.",
                    "How do you present findings to non-technical people?",
                    "What tools do you use for data analysis?"
                ],
                "aptitude": [
                    "A dataset has values 5,10,15,20,25. Find standard deviation.",
                    "If correlation between X and Y is 0.9, what does it mean?",
                    "Sales: Q1=100, Q2=120, Q3=110, Q4=130. Find average.",
                    "What percentage is 45 out of 180?",
                    "If profit margin is 15% and revenue is Rs.80000, find profit."
                ]
            },
            "Hard": {
                "technical": [
                    "Explain window functions in SQL.",
                    "What is A/B testing?",
                    "What is Cohort Analysis?",
                    "Explain time series analysis.",
                    "What is data warehousing?",
                    "Explain ETL process.",
                    "What is the difference between supervised and unsupervised clustering?"
                ],
                "hr": [
                    "Describe a situation where data led to a wrong conclusion.",
                    "How do you ensure data quality?",
                    "Tell me about a time you influenced a business decision with data.",
                    "How do you handle stakeholders who disagree with your analysis?",
                    "Describe your experience with large datasets."
                ],
                "aptitude": [
                    "Given a dataset skewed right, which central tendency measure is best?",
                    "Explain Type I and Type II errors.",
                    "If p-value is 0.03 and significance level is 0.05, reject null hypothesis?",
                    "What is the Central Limit Theorem?",
                    "Explain Bayes theorem with an example."
                ]
            }
        },
        "Web Developer": {
            "Easy": {
                "technical": [
                    "What is HTML?",
                    "What is CSS?",
                    "What is JavaScript?",
                    "What is the difference between id and class in CSS?",
                    "What is a responsive website?"
                ],
                "hr": [
                    "Tell me about yourself.",
                    "Why do you want to be a Web Developer?",
                    "What are your strengths?",
                    "Where do you see yourself in 5 years?",
                    "Why should we hire you?"
                ],
                "aptitude": [
                    "What is 30% of 150?",
                    "Find next: 1, 3, 6, 10, 15, __",
                    "What is 2 to the power of 8?",
                    "If 1 developer completes a task in 5 days, how long for 5 developers?",
                    "If a website loads in 3 seconds, how many pages load in 1 minute?"
                ]
            },
            "Medium": {
                "technical": [
                    "What is the DOM?",
                    "Explain CSS Flexbox.",
                    "What is AJAX?",
                    "What is the difference between GET and POST?",
                    "What is React and why is it used?",
                    "What is Node.js?",
                    "What is REST API?"
                ],
                "hr": [
                    "Show me a project you built.",
                    "How do you debug a web application?",
                    "Describe a difficult coding problem you solved.",
                    "How do you keep up with new web technologies?",
                    "Tell me about working in a development team."
                ],
                "aptitude": [
                    "A webpage has 50 elements. If 30% are divs, how many divs?",
                    "If API response time is 200ms, how many requests in 1 second?",
                    "Find the missing: 2, 6, 12, 20, 30, __",
                    "If server uptime is 99%, how many hours downtime in a year?",
                    "A project has 10 tasks. 40% complete. How many remaining?"
                ]
            },
            "Hard": {
                "technical": [
                    "Explain event loop in JavaScript.",
                    "What is closure in JavaScript?",
                    "Explain promises and async/await.",
                    "What is webpack?",
                    "Explain CORS and how to fix it.",
                    "What is server-side rendering vs client-side rendering?",
                    "Explain microservices architecture."
                ],
                "hr": [
                    "How do you handle tight deadlines?",
                    "Describe a time you improved website performance.",
                    "How do you handle code reviews?",
                    "Tell me about a time you learned a new technology quickly.",
                    "How do you ensure code quality?"
                ],
                "aptitude": [
                    "Binary search on sorted array of 1024 elements: max comparisons?",
                    "Time complexity of bubble sort?",
                    "If website traffic doubles every month, after 6 months from 1000 visitors?",
                    "A CDN reduces load time by 40%. Original 5 seconds. New time?",
                    "Database has 1 million records. Index lookup is O(log n). How many operations?"
                ]
            }
        },
        "Full Stack Developer": {
            "Easy": {
                "technical": [
                    "What is full stack development?",
                    "What is the difference between frontend and backend?",
                    "What is a database?",
                    "What is an API?",
                    "What is Git?"
                ],
                "hr": [
                    "Tell me about yourself.",
                    "Why do you want to be a Full Stack Developer?",
                    "What projects have you built?",
                    "Where do you see yourself in 5 years?",
                    "Why should we hire you?"
                ],
                "aptitude": [
                    "What is 40% of 250?",
                    "Find next: 3, 6, 12, 24, __",
                    "If 2 developers finish in 8 days, how long for 4 developers?",
                    "What is 2 to the power of 10?",
                    "A project has 20 bugs. 25% are fixed. How many remain?"
                ]
            },
            "Medium": {
                "technical": [
                    "Explain MVC architecture.",
                    "What is the difference between SQL and NoSQL?",
                    "What is JWT authentication?",
                    "Explain RESTful API design.",
                    "What is Docker?",
                    "What is the difference between React and Angular?",
                    "What is middleware in Node.js?"
                ],
                "hr": [
                    "Describe a full stack project you built from scratch.",
                    "How do you handle both frontend and backend tasks?",
                    "Tell me about a bug you spent a long time fixing.",
                    "How do you manage your time between frontend and backend?",
                    "Describe your development workflow."
                ],
                "aptitude": [
                    "A server handles 100 requests/second. How many in 1 hour?",
                    "If database query takes 50ms, how many queries in 1 second?",
                    "Find missing: 1, 2, 4, 7, 11, 16, __",
                    "If app has 10000 users and 2% are active, how many active users?",
                    "A project timeline is 3 months. 33% done. How many weeks remain?"
                ]
            },
            "Hard": {
                "technical": [
                    "Explain microservices vs monolithic architecture.",
                    "What is Redis and when do you use it?",
                    "Explain CI/CD pipeline.",
                    "What is GraphQL? Compare with REST.",
                    "Explain database indexing and optimization.",
                    "What is load balancing?",
                    "Explain OAuth 2.0 authentication flow."
                ],
                "hr": [
                    "Describe the most complex project you built.",
                    "How do you ensure security in your applications?",
                    "Tell me about a time you had to learn a new technology quickly.",
                    "How do you handle technical debt?",
                    "Describe your experience with agile development."
                ],
                "aptitude": [
                    "Explain CAP theorem in distributed systems.",
                    "Time complexity of quicksort best/worst case?",
                    "If system has 99.9% uptime, how many minutes downtime per year?",
                    "A cache hit ratio is 80%. Requests: 1000/second. How many go to DB?",
                    "If encryption takes 10ms and 1000 users login simultaneously, total time?"
                ]
            }
        },
        "Data Scientist": {
            "Easy": {
                "technical": [
                    "What is Data Science?",
                    "What is the difference between Data Science and Data Analysis?",
                    "What is Python used for in Data Science?",
                    "What is a machine learning model?",
                    "What is data preprocessing?"
                ],
                "hr": [
                    "Tell me about yourself.",
                    "Why do you want to be a Data Scientist?",
                    "What projects have you worked on?",
                    "Where do you see yourself in 5 years?",
                    "Why should we hire you?"
                ],
                "aptitude": [
                    "What is 20% of 500?",
                    "Find average of 15, 25, 35, 45, 55.",
                    "If dataset has 1000 rows and 10% are duplicates, how many unique rows?",
                    "Find next: 1, 3, 7, 15, 31, __",
                    "A model is 85% accurate on 200 samples. How many correct predictions?"
                ]
            },
            "Medium": {
                "technical": [
                    "What is the difference between classification and regression?",
                    "Explain cross-validation.",
                    "What is feature engineering?",
                    "What is the difference between Random Forest and Decision Tree?",
                    "What is PCA?",
                    "Explain the confusion matrix.",
                    "What is the ROC curve?"
                ],
                "hr": [
                    "Describe a data science project you completed.",
                    "How do you handle imbalanced datasets?",
                    "Tell me about a time your model failed and what you did.",
                    "How do you explain model results to business stakeholders?",
                    "What is your data science workflow?"
                ],
                "aptitude": [
                    "If model precision is 0.8 and recall is 0.6, find F1 score.",
                    "A dataset has 80% class A and 20% class B. What problem is this?",
                    "If train accuracy is 95% and test accuracy is 70%, what is the problem?",
                    "Find standard deviation of: 2, 4, 4, 4, 5, 5, 7, 9.",
                    "If correlation is -0.9, what does it indicate?"
                ]
            },
            "Hard": {
                "technical": [
                    "Explain gradient boosting and XGBoost.",
                    "What is the difference between bagging and boosting?",
                    "Explain SHAP values for model explainability.",
                    "What is time series forecasting? Explain ARIMA.",
                    "What is hypothesis testing?",
                    "Explain dimensionality reduction techniques.",
                    "What is the difference between L1 and L2 regularization?"
                ],
                "hr": [
                    "Describe a time your data analysis changed a business decision.",
                    "How do you ensure reproducibility in your work?",
                    "Tell me about a time you worked with messy data.",
                    "How do you keep up with latest ML research?",
                    "Describe your experience deploying ML models to production."
                ],
                "aptitude": [
                    "Explain the curse of dimensionality.",
                    "If p-value < 0.05, what do you conclude?",
                    "What is the difference between parametric and non-parametric tests?",
                    "A/B test: group A converts 5%, group B converts 7%. Is it significant?",
                    "Explain bias in data collection and its impact on models."
                ]
            }
        },
        "Python Developer": {
            "Easy": {
                "technical": [
                    "What is Python?",
                    "What are Python data types?",
                    "What is the difference between list and tuple?",
                    "What is a function in Python?",
                    "What is a Python module?"
                ],
                "hr": [
                    "Tell me about yourself.",
                    "Why do you prefer Python?",
                    "What Python projects have you built?",
                    "Where do you see yourself in 5 years?",
                    "Why should we hire you?"
                ],
                "aptitude": [
                    "What is 35% of 200?",
                    "Find next: 1, 4, 9, 16, 25, __",
                    "If a loop runs 100 times and takes 2ms each, total time?",
                    "What is 2 to the power of 7?",
                    "A list has 50 items. 40% are removed. How many remain?"
                ]
            },
            "Medium": {
                "technical": [
                    "What is OOP in Python?",
                    "Explain decorators in Python.",
                    "What is a generator in Python?",
                    "What is the difference between deep copy and shallow copy?",
                    "What is exception handling in Python?",
                    "What is list comprehension?",
                    "What is the difference between *args and **kwargs?"
                ],
                "hr": [
                    "Describe a Python project you are proud of.",
                    "How do you debug Python code?",
                    "Tell me about a complex Python problem you solved.",
                    "How do you write clean Python code?",
                    "Describe your experience with Python libraries."
                ],
                "aptitude": [
                    "Time complexity of searching in a Python dictionary?",
                    "If a Python script processes 1000 records in 5 seconds, how long for 5000?",
                    "Find missing: 2, 5, 10, 17, 26, __",
                    "A function calls itself 10 times recursively. How many total calls?",
                    "If list has 1000 elements, binary search takes how many max steps?"
                ]
            },
            "Hard": {
                "technical": [
                    "Explain Python GIL (Global Interpreter Lock).",
                    "What is metaclass in Python?",
                    "Explain asyncio and async/await in Python.",
                    "What is the difference between multiprocessing and multithreading?",
                    "Explain Python memory management.",
                    "What are context managers in Python?",
                    "Explain Python descriptors."
                ],
                "hr": [
                    "Describe the most complex Python system you built.",
                    "How do you optimize Python code for performance?",
                    "Tell me about a time you had to refactor a large Python codebase.",
                    "How do you handle Python package dependency conflicts?",
                    "Describe your experience with Python in production environments."
                ],
                "aptitude": [
                    "What is the time complexity of Python's sort algorithm (Timsort)?",
                    "If recursion depth limit is 1000 and each call uses 1KB, total memory?",
                    "Explain space complexity of storing a graph with V vertices and E edges.",
                    "A Python web server handles 500 requests/second. How many per hour?",
                    "If 3 threads run simultaneously and each takes 4 seconds, total time?"
                ]
            }
        },
        "ML Engineer": {
            "Easy": {
                "technical": [
                    "What is the difference between ML Engineer and Data Scientist?",
                    "What is model deployment?",
                    "What is an API in ML context?",
                    "What is feature scaling?",
                    "What is train/test split?"
                ],
                "hr": [
                    "Tell me about yourself.",
                    "Why do you want to be an ML Engineer?",
                    "What ML projects have you deployed?",
                    "Where do you see yourself in 5 years?",
                    "Why should we hire you?"
                ],
                "aptitude": [
                    "What is 45% of 300?",
                    "If model trains in 2 hours, how long for 5 models?",
                    "Find next: 1, 2, 4, 8, 16, __",
                    "A dataset has 10000 rows. 80% for training. How many training rows?",
                    "If accuracy improves from 75% to 90%, what is % improvement?"
                ]
            },
            "Medium": {
                "technical": [
                    "What is MLOps?",
                    "How do you serve a machine learning model?",
                    "What is model versioning?",
                    "What is data drift?",
                    "What is A/B testing for ML models?",
                    "What is Flask/FastAPI used for in ML?",
                    "What is Docker used for in ML deployment?"
                ],
                "hr": [
                    "Describe an ML model you deployed to production.",
                    "How do you monitor ML models in production?",
                    "Tell me about a time a model failed in production.",
                    "How do you handle model retraining?",
                    "Describe your ML pipeline workflow."
                ],
                "aptitude": [
                    "If model inference takes 50ms, how many predictions per second?",
                    "A model retrains every week with 10000 new samples. Samples in 3 months?",
                    "Find missing: 3, 6, 11, 18, 27, __",
                    "If batch size is 32 and dataset has 3200 samples, how many batches?",
                    "Model accuracy drops from 92% to 85%. What % degradation?"
                ]
            },
            "Hard": {
                "technical": [
                    "Explain CI/CD for ML pipelines.",
                    "What is feature store?",
                    "Explain model quantization and pruning.",
                    "What is Kubernetes used for in ML?",
                    "Explain distributed training.",
                    "What is shadow deployment?",
                    "Explain online vs batch inference."
                ],
                "hr": [
                    "Describe the most complex ML system you built.",
                    "How do you ensure ML model fairness?",
                    "Tell me about a time you improved model performance significantly.",
                    "How do you handle scaling ML systems?",
                    "Describe your experience with cloud ML platforms."
                ],
                "aptitude": [
                    "If model has 1M parameters and each is 4 bytes, total model size?",
                    "GPU processes 1000 samples/second. Time for 1M samples?",
                    "If 10 microservices each have 99.9% uptime, system uptime?",
                    "Model latency p99 is 200ms. What does p99 mean?",
                    "If training cost is $100/hour and takes 8 hours, cost for 10 experiments?"
                ]
            }
        },
        "DevOps Engineer": {
            "Easy": {
                "technical": [
                    "What is DevOps?",
                    "What is CI/CD?",
                    "What is Docker?",
                    "What is Git?",
                    "What is Linux?"
                ],
                "hr": [
                    "Tell me about yourself.",
                    "Why do you want to be a DevOps Engineer?",
                    "What DevOps tools have you used?",
                    "Where do you see yourself in 5 years?",
                    "Why should we hire you?"
                ],
                "aptitude": [
                    "What is 60% of 150?",
                    "If server has 99% uptime, how many hours downtime per year?",
                    "Find next: 2, 4, 8, 16, __",
                    "If deployment takes 10 minutes, how many deployments in 8 hours?",
                    "A team of 5 deploys 3 times each day. Total deployments per week?"
                ]
            },
            "Medium": {
                "technical": [
                    "What is Kubernetes?",
                    "Explain blue-green deployment.",
                    "What is Infrastructure as Code?",
                    "What is Terraform?",
                    "What is Jenkins?",
                    "Explain containerization vs virtualization.",
                    "What is monitoring and observability?"
                ],
                "hr": [
                    "Describe a CI/CD pipeline you built.",
                    "How do you handle a production outage?",
                    "Tell me about a deployment that went wrong.",
                    "How do you ensure system reliability?",
                    "Describe your experience with cloud platforms."
                ],
                "aptitude": [
                    "If pipeline has 5 stages each taking 2 minutes, total deployment time?",
                    "Server costs $0.10/hour. Monthly cost for 3 servers?",
                    "Find missing: 1, 3, 6, 10, 15, __",
                    "If 10 containers each use 512MB RAM, total RAM needed?",
                    "Deployment frequency: 5/day. How many per month?"
                ]
            },
            "Hard": {
                "technical": [
                    "Explain service mesh and Istio.",
                    "What is GitOps?",
                    "Explain chaos engineering.",
                    "What is eBPF?",
                    "Explain distributed tracing.",
                    "What is the difference between horizontal and vertical scaling?",
                    "Explain disaster recovery strategies."
                ],
                "hr": [
                    "Describe the most complex infrastructure you managed.",
                    "How do you handle security in DevOps (DevSecOps)?",
                    "Tell me about a time you reduced deployment time significantly.",
                    "How do you manage technical debt in infrastructure?",
                    "Describe your experience with multi-cloud environments."
                ],
                "aptitude": [
                    "If system handles 10000 RPS and each request uses 1KB, bandwidth needed?",
                    "MTTR is 30 minutes and MTBF is 720 hours. System availability?",
                    "If auto-scaling adds 1 server per 100 users, servers for 1500 users?",
                    "Network latency is 20ms. Round trip time for 5 hops?",
                    "If log retention is 30 days and generates 1GB/day, total storage?"
                ]
            }
        }
    }

    default = {
        "technical": [
            "Tell me about your technical skills.",
            "What programming languages do you know?",
            "Describe a project you built."
        ],
        "hr": [
            "Tell me about yourself.",
            "What are your strengths?",
            "Where do you see yourself in 5 years?"
        ],
        "aptitude": [
            "What is 25% of 200?",
            "Find next: 2, 4, 8, 16, __",
            "If 3 workers finish in 6 days, how long for 6 workers?"
        ]
    }

    role_data = questions.get(role, {})
    difficulty_data = role_data.get(difficulty, default)
    return difficulty_data