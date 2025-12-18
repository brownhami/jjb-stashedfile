# Copyright 2012 Hewlett-Packard Development Company, L.P.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
# WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
# License for the specific language governing permissions and limitations
# under the License.


"""
The Parameters module allows you to specify build parameters for a job.

**Component**: parameters
  :Macro: parameter
  :Entry Point: jenkins_jobs.parameters

Example::

  job:
    name: test_job

    parameters:
      - string:
          name: FOO
          default: bar
          description: "A parameter named FOO, defaults to 'bar'."
"""

from jenkins_jobs.modules.parameters import base_param
import jenkins_jobs.modules.base
import jenkins_jobs.modules.parameters
import xml.etree.ElementTree as XML


def stashed_file_param(registry, xml_parent, data):
    """yaml: file
    A file parameter.

    :arg str name: the target location for the file upload
    :arg str description: a description of the parameter (optional)

    Example::

      parameters:
        - file:
            name: test.txt
            description: "Upload test.txt."
    """
    base_param(
        registry, xml_parent, data, False, "io.jenkins.plugins.file__parameters.StashedFileParameterDefinition"
    )


# class Stashedfile(jenkins_jobs.modules.parameters.Parameters):
#     def gen_xml(self, xml_parent, data):
#         super().gen_xml(xml_parent, data)
#         self.registry.dispatch(
#             "parameter", pdefs, param, component_pos=param_pos
#         )
