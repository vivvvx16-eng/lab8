
pipeline {
    agent any

    environment {
        PACKAGE_NAME = 'count-files'
        PACKAGE_VERSION = '1.0'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'ls -la'
            }
        }

        stage('Test Script') {
            steps {
                sh 'chmod +x count_files.sh'
                sh 'bash -n count_files.sh'
                sh './count_files.sh'
            }
        }

        stage('Static Analysis') {
            agent {
                docker {
                    image 'koalaman/shellcheck-alpine:stable'
                    label 'built-in'
                    args '-u root'
                }
            }
            steps {
                sh 'shellcheck count_files.sh'
            }
        }

        stage('Build Packages') {
            parallel {
                stage('Build RPM') {
                    agent {
                        docker {
                            image 'fedora:latest'
                            label 'built-in'
                            args '-u root'
                        }
                    }
                    steps {
                        sh '''
                            dnf install -y rpm-build rpmdevtools
                            rpmdev-setuptree
                            mkdir -p ~/rpmbuild/SOURCES/count-files-1.0
                            cp count_files.sh ~/rpmbuild/SOURCES/count-files-1.0/
                            cd ~/rpmbuild/SOURCES
                            tar czf count-files-1.0.tar.gz count-files-1.0
                            cp ${WORKSPACE}/packaging/rpm/count-files.spec ~/rpmbuild/SPECS/
                            rpmbuild -ba ~/rpmbuild/SPECS/count-files.spec
                            cp ~/rpmbuild/RPMS/noarch/*.rpm ${WORKSPACE}/
                        '''
                    }
                }

                stage('Build DEB') {
                    agent {
                        docker {
                            image 'ubuntu:latest'
                            label 'built-in'
                            args '-u root'
                        }
                    }
                    steps {
                        sh '''
                            apt-get update
                            apt-get install -y build-essential debhelper
                            mkdir -p build/count-files-1.0
                            cp count_files.sh build/count-files-1.0/
                            cp -r packaging/deb/debian build/count-files-1.0/
                            cd build/count-files-1.0
                            dpkg-buildpackage -us -uc -b
                            cp ../*.deb ${WORKSPACE}/
                        '''
                    }
                }
            }
        }

        stage('Test Packages') {
            steps {
                sh '''
                    ls -lh *.rpm *.deb
                    echo "Packages built successfully"
                '''
            }
        }
    }

    post {
        success {
            archiveArtifacts artifacts: '*.rpm, *.deb'
            echo 'Build completed successfully!'
        }
        failure {
            echo 'Build failed!'
        }
        always {
            deleteDir()
        }
    }
}
   
                
