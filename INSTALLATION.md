# Installation and Execution Guide

This guide gives general setup checks for Big Data practicals on Ubuntu or Ubuntu through Windows Subsystem for Linux (WSL). Install only the tools needed for the practical you want to run.

## 1. Update Ubuntu

```bash
sudo apt update
sudo apt upgrade
```

## 2. Check Java

```bash
java -version
javac -version
```

If Java is missing, install a JDK compatible with your installed Big Data software. For example, some older Hadoop/Hive setups use Java 11:

```bash
sudo apt install openjdk-11-jdk
```

Check the compatibility requirements for your specific versions before changing Java.

## 3. Check Hadoop

```bash
hadoop version
```

For HDFS practicals, make sure Hadoop is configured and the required NameNode/DataNode services are running before using HDFS commands.

## 4. Check Hive

```bash
hive --version
```

Hive requires a compatible Hadoop setup and a configured metastore. Run a Hive script using the method supported by your installation. Example:

```bash
hive -f program.hql
```

Replace `program.hql` with the actual script filename.

## 5. Check Apache Pig

```bash
pig -version
```

Example script command:

```bash
pig program.pig
```

Replace `program.pig` with the actual filename. Pig requires compatible Java and Hadoop configuration where applicable.

## 6. Check Apache Spark

```bash
spark-submit --version
```

Example for a Python Spark program:

```bash
spark-submit program.py
```

Replace `program.py` with the actual filename. Dependencies and commands may differ by practical.

## 7. Running a Practical

1. Open the relevant module folder.
2. Identify the source file and required input data.
3. Check file paths and dependencies in the code.
4. Start any required services.
5. Run the program with the appropriate tool.
6. Check the terminal output or the output location specified by the program.

## Troubleshooting

- **Command not found:** Verify installation and the `PATH` environment variable.
- **Java compatibility error:** Check the software's required JDK version and configure `JAVA_HOME`.
- **HDFS connection refused:** Check Hadoop configuration and ensure the required services are running.
- **Hive metastore error:** Verify metastore configuration, database availability, and version compatibility.
- **Input file not found:** Confirm the file exists and the path in the program is correct.

## Important Notes

- Installation paths and configurations vary by machine and software version.
- These are general instructions; check each module's code for its exact requirements.
- Do not upload credentials, access tokens, private keys, or sensitive configuration files to a public repository.
